
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

LLM = "openai/gpt-oss-20b"
LLM_API_KEY = os.getenv("GROQ")

if not LLM_API_KEY:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

llm = ChatGroq(model=LLM,api_key=LLM_API_KEY)

question = input("Ask Anything: ")
respobj = llm.invoke(question)
print("Answer:", respobj.content)