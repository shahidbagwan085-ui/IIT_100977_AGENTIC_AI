
import streamlit as st
import requests

# Hardcoded credentials
USERNAME = "admin"
PASSWORD = "admin123"

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "logout" not in st.session_state:
    st.session_state.logout = False


# Screen 1: Login
if not st.session_state.logged_in and not st.session_state.logout:

    st.title("Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            if username == USERNAME and password == PASSWORD:
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("Invalid username or password")


# Screen 2: Weather
elif st.session_state.logged_in:

    st.title("Weather Application")
    st.write("Welcome to Weather App!")

    city = st.text_input("Enter City Name")

    if st.button("Get Weather"):

        if city:
            url = f"https://wttr.in/{city}?format=j1"

            try:
                response = requests.get(url, timeout=15)
                response.raise_for_status()

                data = response.json()
                weather = data["current_condition"][0]

                st.subheader("Weather in " + city)
                st.write("Temperature:", weather["temp_C"], "°C")
                st.write("Feels Like:", weather["FeelsLikeC"], "°C")
                st.write("Humidity:", weather["humidity"], "%")
                st.write("Wind Speed:", weather["windspeedKmph"], "km/h")
                st.write("Condition:", weather["weatherDesc"][0]["value"])

            except Exception:
                st.error("Unable to get weather information")

        else:
            st.warning("city name")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.logout = True
        st.rerun()


# Screen 3: Thank You
else:
    st.title("Thank You!")
    st.success("logged out.")
