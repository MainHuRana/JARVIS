
def route_command(command):
    command = " ".join(command.lower().split())
    append_phrases = ("append to file","append file","add to file")
    if any(command == phrase or command.startswith(phrase + " ")
           for phrase in append_phrases):
        return "append_file"
    # READ FILE
    elif any(phrase in command for phrase in [
        "read file",
        "open file",
        "show file",
        "read contents"
    ]):
        return "read_file"

    # OPEN APPLICATION
    elif "open" in command:
        return "open_application"

    # SEARCH WEB
    elif command.startswith("search"):
        return "search_web"

    # CREATE FOLDER
    elif any(phrase in command for phrase in [
        "create folder",
        "make folder",
        "new folder"
    ]):
        return "create_folder"

    # CREATE FILE
    elif any(phrase in command for phrase in [
        "create file",
        "make file",
        "new file"
    ]):
        return "create_file"

    # ATTENDANCE
    elif "attendance" in command:
        return "check_attendance"

    # WRITE FILE
    elif any(phrase in command for phrase in [
        "write in",
        "write in file",
        "write to file",
        "write inside file",
        "put in file",
        "write code in"
    ]):
        return "write_file"

    # TIMETABLE
    elif "schedule" in command or "timetable" in command:
        return "check_timetable"

    else:
        return "general_question"


if __name__ == "__main__":
    while True:
        user_input = input("Boss: ")

        if user_input.lower().strip() == "exit":
            break

        result = route_command(user_input)
        print("JARVIS INTENT:", result)
