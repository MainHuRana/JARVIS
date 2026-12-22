import ollama
from conversation_memory import add_message, get_history
def ask_jarvis(question):
    try:
        response = ollama.chat(
            model = "qwen2.5:3b",
            messages=[
                {
                "role":"system",
                "content": (
                    "You are JARVIS, an intelligent desktop AI assistant."
                    "You are helpful, proffesional, concise and conversational."
                    "Address your creator your Boss."
                )
                },
                {
                    "role" : "user",
                    "content" : question
                }
            ]  
        )
        return response["message"]["content"]
    except Exception as error:
        return f"AI system error: {error}"