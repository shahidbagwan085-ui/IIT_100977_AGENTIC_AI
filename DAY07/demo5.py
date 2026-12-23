from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_model_call
import os

load_dotenv()

@wrap_model_call
def logging_llm_middleware(request, handler):
    print("Calling LLM...")
    response = handler(request)
    print("LLM response received!")
    return response

@wrap_model_call
def context_limiting_middleware(request, handler):
    messages = request.messages[-5:]
    print(f"LLM input messages = {len(messages)}")
    response = handler(
        request.override(messages=messages)
    )
    return response

api_key = os.getenv("GROQ")

if not api_key:
    raise ValueError("GROQ API not found ")

llm = init_chat_model(
    "groq:openai/gpt-oss-20b",
    api_key=api_key,
    temperature=0.0
)

agent = create_agent(
    model=llm,
    tools=[],
    middleware=[
        logging_llm_middleware,
        context_limiting_middleware
    ],
    system_prompt="""
        You are a helpful assistant.
        Answer the user question in short.
    """
)
conversation = []
while True:
    question = input("\nAsk anything: ")
    if question.lower() == "exit":
        print("Chatbot stopped!")
        break

    conversation.append({
        "role": "user",
        "content": question
    })
    try:
        result = agent.invoke({
            "messages": conversation
        })

        answer = result["messages"][-1]
        print("\nAnswer:", answer.content)

        conversation = result["messages"]
    except Exception as err:
        print("\nError:", err)