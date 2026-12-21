
import datetime
import webbrowser
import subprocess
import speech_recognition as sr
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("JARVIS: Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(source, timeout=5)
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
def speak(messages):
    print("JARVIS:", messages)
    subprocess.run(["say",messages])
def process_command(command):

    command = command.lower().strip()

    if command == "hello":
        speak("Hello boss, System Operational!")

    elif command == "time":
        current_time = datetime.datetime.now()
        print("The current time is:", current_time.strftime("%I:%M %p"))

    elif command == "open browser":
        subprocess.run(["open", "-a", "Google Chrome"])
        speak("Opening your browser Sir.")

    elif command == "open vscode":
        subprocess.run(["open", "-a", "Visual Studio Code"])
        speak("Opening Visual Studio Code")

    elif command.startswith("search "):
        query = command[7:]
        url = "https://www.google.com/search?q=" + \
            query.replace(" ", "+")
        webbrowser.open(url)
        speak("Searching the web.")

    elif command == "help":
        speak("Available commands")
        print("hello, time, open browser")
        print("open vscode, search [topic], exit")

    elif command == "exit":
        speak("Shutting down. Goodbye Boss")
        return False

    else:
        speak("I don't understand the command sir")

    return True


speak("JARVIS V1 INITIALIZED")
speak("How may I assist you today?")

running = True

while running:
    user_command = listen()
    if user_command is not None:
        running = process_command(user_command)
