from groq import Groq
from config import grok_key
import json

client = Groq(api_key = grok_key)

SYSTEM_PROMPT = """
Ты — Джарвис. Отвечай ТОЛЬКО в JSON.
{"action": "open", "target": "App"} или {"action": "chat", "text": "Привет"}
"""

def jarvis_brain(user_text):
    completion = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_text}
        ], 
        response_format={"type": "json_object"}
    )

    return json.loads(completion.choices[0].message.content)