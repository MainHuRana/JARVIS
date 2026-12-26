
import subprocess
import speech_recognition as sr
import re
from ai_brain import ask_jarvis
from command_router import route_command
from action_handler import (
    open_application,
    search_web,
    create_folder,
    create_file,
    write_file,
    read_file,
    append_file
)
from wakeword import wait_for_wake_word


def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("JARVIS: Listening for your command...")

        try:
            audio = recognizer.listen(
                source,
                timeout=5,
                phrase_time_limit=10
            )

            command = recognizer.recognize_google(audio)

            print("YOU:", command)
            return command

        except sr.UnknownValueError:
            print("JARVIS: Could not understand you.")

        except sr.WaitTimeoutError:
            print("JARVIS: No speech detected.")

        except sr.RequestError:
            print("JARVIS: Recognition service unavailable.")

    return None


def speak(message):
    print("JARVIS:", message)
    subprocess.run(["say", message])


def process_command(command):
    raw_command = command.strip()
    intent = route_command(command)

    print("JARVIS INTENT:", intent)

    command = command.lower().strip()

    if command == "hello":
        speak("Hello Boss, System Operational!")

    elif intent == "read_file":

        markers = [
            "read file",
            "open file",
            "show file",
            "read contents"
        ]

        marker = next(
            (m for m in markers if command.startswith(m)),
            None
        )

        if marker is None:
            speak("Please specify the file name, Boss.")

        else:
            filename = command[len(marker):].strip()

            if not filename:
                speak("Please specify the file name, Boss.")

            else:
                speak(f"Reading {filename}, Boss.")

                response = read_file(filename)

                print("\n--- FILE CONTENTS ---")
                print(response)
                print("--- END OF FILE ---\n")

                speak("File contents displayed, Boss.")

    elif intent == "open_application":
        response = open_application(command)
        speak(response)

    elif intent == "create_folder":
        response = create_folder(command)
        speak(response)

    elif intent == "create_file":
        response = create_file(command)
        speak(response)
    elif intent == "append_file":
        match = re.fullmatch(
        r"(?:append(?:\s+to)?|add\s+to)\s+file\s+(.+?)\s+content\s+(.+)",
        raw_command,
        re.IGNORECASE,
)
        if match:
            filename, content = match.groups()
            response = append_file(filename, content)
        else:
            response = "Try saying append to file notes dot txt content hello."

        speak(response)
    elif intent == "write_file":

        markers = [
            "write in",
            "write in file",
            "write to file",
            "write inside file",
            "put in file",
            "add to file",
            "write code in"
        ]

        lower_command = command.lower()

        marker = next(
            (m for m in markers if lower_command.startswith(m)),
            None
        )

        if marker is None or "content" not in lower_command:
            speak("Please specify the file name and content.")

        else:
            start = len(marker)
            separator = lower_command.find("content", start)

            filename = command[start:separator].strip()
            content = command[separator + len("content"):].strip()

            if not filename or not content:
                speak("Please provide both filename and file content.")

            else:
                response = write_file(filename, content)
                speak(response)

    elif intent == "check_attendance":
        speak("Attendance integration is not available yet.")

    elif intent == "check_timetable":
        speak("Timetable integration is not available yet.")

    elif intent == "search_web":
        response = search_web(command)
        speak(response)

    elif command == "help":
        speak("Available commands.")
        print("hello, open browser, open vscode")
        print("search topic, create file, create folder")
        print("read file, write in file, help, exit")

    elif command == "exit":
        speak("Shutting down. Goodbye Boss.")
        return False

    else:
        ask_jarvis(command)

    return True


def main():

    speak("JARVIS V2 initialized.")

    running = True

    while running:

        wait_for_wake_word()

        speak("Yes Boss?")

        user_command = listen()

        if user_command is not None:
            running = process_command(user_command)


if __name__ == "__main__":
    main()
