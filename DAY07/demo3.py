<<<<<<< HEAD
import streamlit as st

st.title("Demo 3")
st.write("Hello from Streamlit!")
=======
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.tools import tool
from datetime import datetime
import requests
import os
from dotenv import load_dotenv

load_dotenv()

@tool
def calculator(expression: str) -> str:
    "This tool solve arithmetic expression with operators like +, -, *, /, etc"
    result:str = eval(expression)
    print(f"calculator: {expression} = {result}")
    return result

@tool
def get_weather(city:str) -> str:
    """
    This tool returns the current weather of given city in JSON format or 'ERROR'.
    Do not use this tool for historic weather or weather prediction.
    """
    WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
    weather_params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_KEY"),
        "units": "metric"
    }
    try:
        print(f"get_weather: {city}")
        resp = requests.get(WEATHER_URL, weather_params)
        resp.raise_for_status()
        return resp.text
    except Exception as err:
        return "ERROR: " + str(err)

@tool
def write_file(filename:str, contents:str) -> None:
    """
    This tool writes the given contents into the given file on disk.
    If file is not present, a new file will be created.
    By default, file will be saved in current directory.
    """
    print(f"write_file: {filename}")
    with open(filename, "w") as file:
        file.write(contents)

@tool
def current_datetime():
    """
    This too returns current date time in "dd-MMM-yyyy_hh-mm-ss" format.
    """
    dt = datetime.now().strftime("%d-%b-%Y_%I-%M-%S")
    print(f"current_datetime: {dt}")
    return dt

llm = init_chat_model(
        "groq:qwen/qwen3.8-27b", 
        api_key = os.getenv("GROQ"),
        temperature = 0.0
    )
tools = [ calculator, get_weather, write_file, current_datetime ]

agent = create_agent(
            model=llm, 
            tools=tools, 
            system_prompt="""
                You are helpful assistant.
                Answer the user question in short.
                If suitable, prefer using available tools to answer the question.
            """
        )

while True:
    question = input("Ask anything: ")
    if question == "exit":
        break
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": question}
        ]
    })

    #for msg in result["messages"]:
    #    print(msg)
    answer = result["messages"][-1]
    print("Answer:", answer.content)
>>>>>>> 0b62b37dcd7fee9947d1d36f85e7fc131990d973
