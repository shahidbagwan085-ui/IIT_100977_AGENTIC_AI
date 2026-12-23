
import streamlit as st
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
    """Solve arithmetic expressions like +, -, *, /."""
    try:
        result = eval(expression)
        print(f"calculator: {expression} = {result}")
        return str(result)
    except Exception as err:
        return "ERROR: " + str(err)

@tool
def get_weather(city: str) -> str:
    """Get current weather of a given city."""
    WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"

    weather_params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_KEY"),
        "units": "metric"
    }

    try:
        print(f"get_weather: {city}")
        resp = requests.get(
            WEATHER_URL,
            params=weather_params,
            timeout=15
        )
        resp.raise_for_status()
        return resp.text
    except Exception as err:
        return "ERROR: " + str(err)

@tool
def write_file(filename: str, contents: str) -> str:
    """Write contents into a file in the current directory."""
    try:
        print(f"write_file: {filename}")

        with open(filename, "w", encoding="utf-8") as file:
            file.write(contents)

        return f"File '{filename}' created successfully."

    except Exception as err:
        return "ERROR: " + str(err)

@tool
def current_datetime() -> str:
    """Return current date and time."""
    dt = datetime.now().strftime("%d-%b-%Y_%I-%M-%S")
    print(f"current_datetime: {dt}")
    return dt

llm = init_chat_model(
    "groq:openai/gpt-oss-20b",
    api_key=os.getenv("GROQ"),
    temperature=0.0
)

tools = [
    calculator,get_weather, write_file,current_datetime
]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a helpful assistant.
    Answer the user question in short.
    Use available tools whenever suitable.
    Use calculator for calculations.
    Use get_weather for current weather.
    Use write_file when the user asks to create or save a file.
    Use current_datetime when the user asks for date or time.
    """
)


st.title("Multi-Tool AI Agent")
st.caption("Powered by LangChain, Groq and Streamlit")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

question = st.chat_input("Ask anything...")
if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("AI Agent is thinking..."):
            try:
                result = agent.invoke({
                    "messages": [
                        {"role": "user", "content": question}
                    ]
                })
                answer = result["messages"][-1].content
            except Exception as err:
                answer = f"Error: {str(err)}"
            st.markdown(answer)
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })