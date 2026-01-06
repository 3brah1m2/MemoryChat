import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

api = os.getenv("API_KEY")

client = Groq(
    api_key=api,
)
path = "memory/personal_info.json"

N = 4
PATH = "memory/msg_hist.json"

def load_history():
    if os.path.exists(PATH):
        with open(PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_history(history):
    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(history, f)

def add_message(role, content):
    history = load_history()
    history.append({"role": role, "content": content})
    history = history[-N:]
    save_history(history)
    return history

def load_memory(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def responder(message):
    history = add_message("user", message)

    chat_completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history
    )

    answer = chat_completion.choices[0].message.content
    add_message("assistant", answer)
    return answer
