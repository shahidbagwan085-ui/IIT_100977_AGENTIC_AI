import requests
import json
import os
import dotenv

LLM_URL = "https://api.groq.com/openai/v1/chat/completions"
LLM_API_KEY = os.getenv("GROQ")
LLM = "openai/gpt-oss-120b"

while True:
    question = input("Ask any question: ")
    if question == "exit":
        break
    req_body = {
        "model": LLM,
        "messages": [
            {
                "role": "user",
                "content": question
            }
        ]
    }
    req_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {LLM_API_KEY}"
    }
    try:
        response = requests.post(LLM_URL, data=json.dumps(req_body), headers=req_headers)
        response.raise_for_status()
        result = response.json()
        answer = result["choices"][0]["message"]["content"]
        print("Answer:", answer)
    except Exception as err:
        print("ERROR:", err)