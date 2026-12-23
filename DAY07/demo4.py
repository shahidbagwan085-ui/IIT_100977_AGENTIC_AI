# Agent Chatbot (no tools)
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from dotenv import load_dotenv
import os

load_dotenv()

llm = init_chat_model(
        "groq:openai/gpt-oss-20b", 
        api_key = os.getenv("GROQ"),
        temperature = 0.0
    )

agent = create_agent(
            model=llm, 
            tools=[], 
            system_prompt="""
                You are helpful assistant.
                Answer the user question in short.
            """
        )


conversation = []
while True:
    question = input("\nAsk anything: ")
    if question == "exit":
        break
    conversation.append({"role": "human", "content": question})
    result = agent.invoke({
        "messages": conversation
    })
    answer = result["messages"][-1]
    print("Answer:", answer.content)

    conversation = result["messages"]