
import subprocess
import webbrowser
import os
BASE_DIR = os.path.abspath(os.path.expanduser("~/Documents"))
def get_file_path(filename):
    filename = filename.strip()
    filename = filename.replace(" dot ",".")
    file_path = os.path.abspath(
        os.path.join(BASE_DIR, filename)
    )
    if os.path.commonpath([BASE_DIR,file_path]) != BASE_DIR:
        raise ValueError("access outside jarvis workspace is not allowed.")
    return file_path
# 1. OPEN APPLICATION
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


# 2. SEARCH WEB
def search_web(command):
    query = command.lower().replace("search", "", 1).strip()

    url = "https://www.google.com/search?q=" + query.replace(" ", "+")
    webbrowser.open(url)

    return "Searching the web Boss."


# 3. CREATE FOLDER
def create_folder(command):
    folder_name = command.strip()

    for phrase in ["make folder", "create folder", "new folder"]:
        folder_name = folder_name.replace(phrase, "", 1)

    folder_name = folder_name.strip()

    if not folder_name:
        return "Please tell me the folder name, Boss."

    folder_path = get_file_path(folder_name)

    if os.path.exists(folder_path):
        return "Boss, a file or folder with this name already exists."

    try:
        os.makedirs(folder_path)
        return f"Folder {folder_name} created successfully on your Desktop."

    except OSError as error:
        return f"Unable to create folder: {error}"


# 4. CREATE FILE
def create_file(command):
    file_name = command.strip()
    file_name = file_name.replace(" dot ", ".")

    for phrase in ["make file", "create file", "new file"]:
        file_name = file_name.replace(phrase, "", 1)

    file_name = file_name.strip()

    if not file_name:
        return "Please enter the file name, Boss."

    file_path = get_file_path(file_name)

    if os.path.exists(file_path):
        return "Boss, a file or folder with this name already exists."

    try:
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "x") as file:
            pass

        return f"File {file_name} created successfully in Documents."

    except OSError as error:
        return f"Unable to create file: {error}"

def append_file(filename,content):
    filename = filename.strip()
    try:
        file_path = os.path.realpath(get_file_path(filename))
        base = os.path.realpath(BASE_DIR)
        if os.path.commonpath([base,file_path]) != base:
            return "Boss, that path is outside the workspace."
        if not os.path.isfile(file_path):
            return "Boss, I could not find that file."
        with open(file_path,"a",encoding="utf-8") as file:
            file.write(content)
        return f"Boss, I added the text in {filename}"
    except (OSError,ValueError) as error:
        return f"Could not append the file. {error}"

# 5. WRITE FILE
def write_file(filename, content):
    filename = filename.strip()
    filename = filename.replace(" dot ", ".")

    if not filename:
        return "Please enter the file name, Boss."

    file_path = get_file_path(filename)

    if not os.path.isfile(file_path):
        return "Boss, I could not find your desired file."

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(content)

        return f"Content in {filename} was written successfully!"

    except OSError as error:
        return f"Unable to write to file: {error}"


# 6. READ FILE
def read_file(file_path):
    file_path = file_path.strip()
    file_path = file_path.replace(" dot ", ".")

    file_path = get_file_path(file_path)

    if not os.path.isfile(file_path):
        return "Boss, I could not find your desired file."

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()

    except OSError as error:
        return f"Error reading file: {error}"
