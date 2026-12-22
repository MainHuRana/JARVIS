def route_command(command):
    command = command.lower().strip()
    if "open" in command:
        return "open_application"
    elif command.startswith("search"):
        return "search_web"
    elif "attendance" in command:
        return "check_attendance"
    elif "schedule" in command or "timetable" in command:
        return "check_timetable"
    else:
        return "general_question"
    
if __name__ == "__main__":
    while True:
        user_input = input("Boss: ")
        if user_input.lower() == "exit":
            break
        result = route_command(user_input)
        print("JARVIS INTENT", result)
    