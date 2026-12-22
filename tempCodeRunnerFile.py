
import subprocess
import speech_recognition as sr
from ai_brain import ask_jarvis
from command_router import route_command
def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("JARVIS: Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=3)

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
