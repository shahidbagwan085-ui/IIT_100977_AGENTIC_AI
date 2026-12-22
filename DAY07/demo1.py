
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os

load_dotenv()

llm = init_chat_model(
    "groq:openai/gpt-oss-20b",
    api_key=os.getenv("GROQ"),
    temperature=0.0,
    max_tokens=1026
)

while True:
    question = input("Ask anything: ")

    if question.lower() == "exit":
        break

    answer = llm.invoke(question)
    print("Answer:", answer.content)
