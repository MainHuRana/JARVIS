
import subprocess
import webbrowser
import os


def open_application(command):
    command = command.lower()

    if "chrome" in command or "browser" in command:
        subprocess.run(["open", "-a", "Google Chrome"])
        return "Opening Google Chrome Boss."

    elif "vs code" in command or "visual studio code" in command:
        subprocess.run(["open", "-a", "Visual Studio Code"])
        return "Opening Visual Studio Code Boss."

    else:
        return "I don't understand your command, Boss."


def search_web(command):
    query = command.lower().replace("search", "", 1).strip()

    url = "https://www.google.com/search?q=" + query.replace(" ", "+")
    webbrowser.open(url)

    return "Searching the web Boss."


def create_folder(command):
    folder_name = command.strip()

    for phrase in ["make folder", "create folder", "new folder"]:
        folder_name = folder_name.replace(phrase, "", 1)

    folder_name = folder_name.strip()

    if not folder_name:
        return "Please tell me the folder name, Boss."

    folder_path = os.path.expanduser(
        f"~/Desktop/{folder_name}"
    )

    if os.path.exists(folder_path):
        return "Boss, a file or folder with this name already exists."

    try:
        os.makedirs(folder_path)
        return f"Folder {folder_name} created successfully on your Desktop."

    except OSError as error:
        return f"Unable to create folder: {error}"


def create_file(command):
    file_name = command.strip()
    file_name = file_name.replace(" dot ", ".")

    for phrase in ["make file", "create file", "new file"]:
        file_name = file_name.replace(phrase, "", 1)

    file_name = file_name.strip()

    if not file_name:
        return "Please enter the file name, Boss."

    file_path = os.path.expanduser(
        f"~/Desktop/{file_name}"
    )

    if os.path.exists(file_path):
        return "Boss, a file or folder with this name already exists."

    try:
        with open(file_path, "x") as file:
            pass

        return f"File {file_name} created successfully on your Desktop."

    except OSError as error:
        return f"Unable to create file: {error}"


def write_file(filename, content):
    filename = filename.strip()
    filename = filename.replace(" dot ", ".")

    if not filename:
        return "Please enter the file name, Boss."

    file_path = os.path.expanduser(
        f"~/Desktop/{filename}"
    )

    if not os.path.isfile(file_path):
        return "Boss, I could not find your desired file."

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        return f"Content in {filename} was written successfully!"

    except OSError as error:
        return f"Unable to write to file: {error}"
