from google import genai
import os

LLM = "gemini-2.5-flash"
question = input("Ask Anything: ")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
respobj = client.models.generate_content(model=LLM, contents=question)
print("Answer:", respobj.text)