import os
import json
from groq import Groq
from ai.prompts import PROMPT_EXTRACTOR
from dotenv import load_dotenv

load_dotenv()

api = os.getenv("API_KEY")

client = Groq(
    api_key=api,
)
path = "memory/personal_info.json"

def load_memory(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except:
        return {}

def merge_memory(old, new):
    for key, value in new.items():
        if isinstance(value, list):
            old.setdefault(key, [])
            for item in value:
                if item not in old[key]:
                    old[key].append(item)
        else:
            old[key] = value
    return old

def save_memory(path, memory):
    with open(path, 'w') as f:
        json.dump(memory, f, indent=2)


def extractor(message):
    content = PROMPT_EXTRACTOR + f'Message: {message}.'
    chat_completion = client.chat.completions.create(
    messages = [
    {
        "role": "user",
        "content": f"{content}."
    }
],
    model="llama-3.3-70b-versatile",
)
    answer =  chat_completion.choices[0].message.content
    json_answer = json.loads(answer)
    existing_memory = load_memory(path)
    merged = merge_memory(existing_memory, json_answer)
    save_memory(path, merged)

