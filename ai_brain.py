
import ollama
import subprocess
from conversation_memory import add_message, get_history


def ask_jarvis(question):
    try:
        add_message("user", question)

        messages = [
            {
                "role": "system",
                "content": (
                    "You are JARVIS, an intelligent desktop AI assistant. "
                    "You are helpful, professional, concise and conversational. "
                    "Address your creator as Boss."
                )
            }
        ]

        messages.extend(get_history())

        response = ollama.chat(
            model="qwen2.5:3b",
            messages=messages,
            stream=True
        )

        full_response = ""
        sentence_buffer = ""
        speech_process = None

        for chunk in response:
            text = chunk["message"]["content"]

            print(text, end="", flush=True)

            full_response += text
            sentence_buffer += text

            if any(mark in sentence_buffer for mark in [".", "!", "?"]):

                if speech_process is not None:
                    speech_process.wait()

                speech_process = subprocess.Popen(
                    ["say", sentence_buffer.strip()]
                )

                sentence_buffer = ""

        if sentence_buffer.strip():

            if speech_process is not None:
                speech_process.wait()

            speech_process = subprocess.Popen(
                ["say", sentence_buffer.strip()]
            )

        if speech_process is not None:
            speech_process.wait()

        add_message("assistant", full_response)

        return full_response

    except Exception as error:
        return f"AI system error: {error}"
