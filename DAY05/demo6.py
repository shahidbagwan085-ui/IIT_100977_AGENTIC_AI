
from langchain.chat_models import init_chat_model

LLM = "qwen3.5:4b"
LLM_API_KEY = "dummy-key"

llm = init_chat_model(model=LLM,model_provider="ollama")

while True:
    question = input("Ask Anything: ")
    if question.lower() == "exit":
        break
    respobj = llm.invoke(question)
    print("Answer:", respobj.content)
