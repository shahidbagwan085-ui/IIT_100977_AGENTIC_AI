from openai import OpenAI
import os

LLM="openai/gpt-oss-20b"
LLM_URL = "https://api.groq.com/openai/v1"
client = OpenAI(
            api_key=os.getenv("GROQ_API_KEY"),
            base_url=LLM_URL
        )
question = input("Ask anything: ")
respobj = client.chat.completions.create(
    model=LLM,
    messages=[
        {
            "role": "user",
            "content": question
        }
    ]
)
answer = respobj.choices[0].message.content
print("Answer:", answer)