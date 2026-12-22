import subprocess
import webbrowser

def open_application(command):
    command = command.lower()
    if "chrome" in command or "browser" in command:
        subprocess.run(["open","-a","Google Chrome"])
        return "Opening Google Chrome Boss."
    elif "vs code" in command or "visual studio code" in command:
        subprocess.run(["open","-a","Visual Studio Code"])
        return "Opening Visual Studio Code Boss."
    else:
        return "I dont understand your command sir."

def search_web(command):
    query = command.lower().replace("search","",1).strip()
    url = "https://www.google.com/search?q=" + query.replace(" ","+")
    webbrowser.open(url)
    return "Searching the web Boss"