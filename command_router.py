
def route_command(command):
    command = command.lower().strip()

    if "open" in command:
        return "open_application"

    elif command.startswith("search"):
        return "search_web"

    elif any(phrase in command for phrase in [
        "create folder",
        "make folder",
        "new folder"
    ]):
        return "create_folder"
    elif any(phrase in command for phrase in [
        "create file",
        "make file",
        "new file"
        ]):
        return "create_file"
        

    elif "attendance" in command:
        return "check_attendance"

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
