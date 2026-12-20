from langchain_ollama import ChatOllama

LLM = "qwen3.5:4b"
llm = ChatOllama( model=LLM,temperature=0)

question = input("Ask Anything: ")
respobj = llm.invoke(question)
print("\nAnswer:", respobj.content)