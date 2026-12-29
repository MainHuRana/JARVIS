import json
import re
from pathlib import Path

import ollama

from conversation_memory import add_message, get_history
from voice_interrupt import speak


PROFILE_FILE = Path(__file__).with_name("creator_profile.json")


def _load_profile():
    """Read the editable public profile, independently of chat history."""
    try:
        data = json.loads(PROFILE_FILE.read_text(encoding="utf-8"))
        for key in ("name", "project", "about"):
            if not isinstance(data[key], str) or not data[key].strip():
                raise ValueError(f"Please fill in {key}")
        story = data["journey"]
        if not isinstance(story, list) or not story or not all(
            isinstance(line, str) and line.strip() for line in story
        ):
            raise ValueError("journey must be a list of sentences")
        return data
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Creator profile unavailable: {error}")
        return None


def _words(text):
    return " ".join(re.findall(r"\w+", text.casefold().replace("’", "'")))


def _profile_answer(question, history, profile):
    """Give consistent answers to common creator questions and follow-ups."""
    q = _words(question)
    name = profile["name"] if profile else ""
    last_answer = next(
        (m["content"] for m in reversed(history) if m.get("role") == "assistant"),
        "",
    )
    in_context = bool(name and _words(name) in _words(last_answer))
    named = bool(name and f" {_words(name)} " in f" {q} ")
    creator = re.search(r"\byour (?:creator|maker|developer|builder)\b", q)
    made_you = re.search(
        r"\bwho (?:created|made|built|designed|developed|programmed) "
        r"(?:you|jarvis|this assistant)\b", q
    )
    if re.search(r"\b(?:qwen|ollama|language model|model weights)\b", q):
        return None

    follow_up = in_context and re.search(
        r"\b(?:he|him|his|she|her|they|them|their|that person)\b", q
    )
    if not (creator or made_you or named or follow_up):
        return None
    if not profile:
        return "I can't read my creator's profile right now."

    if re.search(r"\b(?:journey|story|background|started|began)\b", q) or (
        re.search(r"\bhow (?:did|has)\b", q)
        and re.search(r"\b(?:build|create|make|develop|built|created)\b", q)
    ):
        return f"{name} created me. " + " ".join(profile["journey"])

    if re.search(r"\b(?:phone|email|address|password|private|secret|birthday|age|how old)\b", q):
        return "I can share my creator's public bio and project story."

    if made_you or re.search(r"\bwho (?:is|s) your (?:creator|maker|developer|builder)\b", q):
        return f"{name} created me. {profile['project']}"

    if re.search(
        r"\b(?:who is|who s|tell me about|tell me more about|introduce|"
        r"interests|interested in|study|studies|studying|skills|college)\b", q
    ):
        return f"{name} is my creator. {profile['about']}"

    return None


def _system_prompt(profile):
    instructions = (
        "You are JARVIS, a helpful and concise macOS voice assistant. "
        "Address your creator as Boss. When speaking about your creator to someone "
        "else, use their name. You cannot identify a speaker by voice. "
        "Use only the public profile below for facts about your creator. "
        "Never use past chats as biographical facts or reveal private details. "
        "If a fact is missing, say you don't know. The creator built this assistant. "
        "Do not credit them with creating Qwen or Ollama. "
        "Only mention the profile when relevant.\nPublic creator profile:\n"
    )
    facts = json.dumps(profile, ensure_ascii=False) if profile else "Unavailable"
    return instructions + facts


def _sentences(parts):
    buffer = ""
    for text in parts:
        buffer += text or ""
        while True:
            match = re.search(r"""[.!?]+["'”’)\]]*\s+""", buffer)
            if not match:
                break
            yield buffer[:match.end()]
            buffer = buffer[match.end():]
    if buffer.strip():
        yield buffer


def ask_jarvis(question):
    try:
        add_message("user", question)
        history = list(get_history())
        profile = _load_profile()
        answer = _profile_answer(question, history, profile)

        stream = None
        if answer is not None:
            parts = [answer]
        else:
            print("JARVIS: Thinking...")
            stream = ollama.chat(
                model="qwen2.5:3b",
                messages=[{"role": "system", "content": _system_prompt(profile)}] + history,
                stream=True,
                keep_alive=-1,
            )
            parts = (chunk["message"]["content"] for chunk in stream)

        completed = []
        try:
            for sentence in _sentences(parts):
                if speak(sentence.strip()):
                    print("JARVIS: Interrupted.")
                    break
                completed.append(sentence)
        finally:
            close = getattr(stream, "close", None)
            if callable(close):
                close()

        reply = "".join(completed).strip()
        if reply:
            add_message("assistant", reply)
        return reply

    except Exception as error:
        message = f"AI system error: {error}"
        print(message)
        return message
