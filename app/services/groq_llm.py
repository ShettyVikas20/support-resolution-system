# services/groq_llm.py
import requests
from app.config import GROQ_API_KEY

def call_groq(prompt):
    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "model": "openai/gpt-oss-120b",
        "messages": [{"role": "user", "content": prompt}],
    }

    res = requests.post(url, headers=headers, json=data)

    response_json = res.json()

    # ✅ DEBUG PRINT (VERY IMPORTANT)
    print("Groq Response:", response_json)

    # ✅ SAFE HANDLING
    if "choices" not in response_json:
        return f"❌ Groq API Error: {response_json}"

    return response_json["choices"][0]["message"]["content"]