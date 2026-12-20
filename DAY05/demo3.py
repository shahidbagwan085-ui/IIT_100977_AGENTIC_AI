from langchain_google_genai import ChatGoogleGenerativeAI
import os

LLM = "gemini-2.5-flash"
LLM_API_KEY = os.getenv("GEMINI_API_KEY")
llm = ChatGoogleGenerativeAI(model=LLM, google_api_key=LLM_API_KEY)

question = input("Ask Anything: ")
respobj = llm.invoke(question)
print("Answer:", respobj.content)