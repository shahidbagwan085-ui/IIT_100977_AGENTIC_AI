from langchain_ollama import ChatOllama

LLM = "qwen3.5:4b"

llm = ChatOllama(model=LLM)

question = input("Ask Anything: ")

respobj = llm.invoke(question)

print("Answer:", respobj.content)