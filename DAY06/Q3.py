
# Weather Assistant

import os
import streamlit as st
import requests
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

LLM = "groq:openai/gpt-oss-20b"
llm = init_chat_model(
    LLM,
    api_key=os.getenv("GROQ")
)

def get_weather(city):
    WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
    weather_params = {
        "q": city,
        "appid": os.getenv("OPENWEATHER_KEY"),
        "units": "metric"
    }
    try:
        resp = requests.get(
            WEATHER_URL,
            params=weather_params,
            timeout=15
        )
        resp.raise_for_status()
        return resp.json()

    except Exception as err:
        return {"error": str(err)}


st.title("Weather Assistant")
st.write("Get current weather information and understand it in simple English.")

city = st.text_input("Enter City Name")

question = st.text_input(
    "Ask anything related to weather",
    placeholder="Example: Should I carry an umbrella?"
)

if st.button("Get Weather"):

    if not city:
        st.warning("Please enter a city name.")

    elif not os.getenv("OPENWEATHER_KEY") or not os.getenv("GROQ"):
        st.error("Please configure API keys in your .env file.")

    else:
        with st.spinner("Fetching weather information..."):

            weather = get_weather(city)

            if "error" in weather:
                st.error(weather["error"])

            else:
                st.subheader("Current Weather")

                st.write("**City:**", weather["name"])
                st.write("**Temperature:**", str(weather["main"]["temp"]) + " °C")
                st.write("**Feels Like:**", str(weather["main"]["feels_like"]) + " °C")
                st.write("**Humidity:**", str(weather["main"]["humidity"]) + "%")
                st.write("**Weather:**", weather["weather"][0]["description"])
                st.write("**Wind Speed:**", str(weather["wind"]["speed"]) + " m/s")

                prompt = f"""
                You are a helpful weather assistant.

                Explain the weather conditions in simple English.
                Answer the user's question based only on the given
                weather details.

                City: {city}
                Current Weather: {weather}

                User Question: {question if question else "Explain today's weather."}

                Give a simple and understandable answer.
                """

                with st.spinner("AI is analyzing the weather..."):
                    try:
                        answer = llm.invoke(prompt)

                        st.subheader("AI Weather Explanation")
                        st.success(answer.content)

                    except Exception as err:
                        st.error("LLM Error: " + str(err))
