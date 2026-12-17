
import streamlit as st
import pandas as pd
import pandasql as ps
import os
from datetime import datetime

st.set_page_config(page_title="CSV Data Explorer", )




USERNAME = "admin"
PASSWORD = "admin123"


USER_FILE = "users.csv"
HISTORY_FILE = "userfiles.csv"

if not os.path.exists(USER_FILE):
    pd.DataFrame(columns=["userid", "password"]).to_csv(
        USER_FILE, index=False
    )

if not os.path.exists(HISTORY_FILE):
    pd.DataFrame(columns=["userid", "filename", "datetime"]).to_csv(
        HISTORY_FILE, index=False
    )


if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "userid" not in st.session_state:
    st.session_state.userid = ""

if "df" not in st.session_state:
    st.session_state.df = None

if "filename" not in st.session_state:
    st.session_state.filename = ""


st.sidebar.title("CSV Explorer")

if not st.session_state.logged_in:
    menu = st.sidebar.radio(
        "Menu",
        ["Home", "Login", "Register"]
    )
else:
    menu = st.sidebar.radio(
        "Menu",
        ["Explore CSV", "See History", "Logout"]
    )


if not st.session_state.logged_in and menu == "Home":

    st.title("Welcome to CSV Data Explorer")
    st.write("Upload and explore CSV files using SQL queries.")
    st.info("Please login to access the application.")

elif not st.session_state.logged_in and menu == "Login":

    st.title("Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        submitted = st.form_submit_button("Login")

        if submitted:
            if username == USERNAME and password == PASSWORD:

                st.session_state.logged_in = True
                st.session_state.userid = username

                st.success("Login Successful!")
                st.rerun()

            else:
                st.error("Invalid Username or Password")


elif not st.session_state.logged_in and menu == "Register":

    st.title("Register")

    st.write("Registration is disabled. Use the admin account.")

    st.code("Username: admin\nPassword: admin123")


elif st.session_state.logged_in and menu == "Explore CSV":

    st.title("CSV Data Explorer")
    st.write("Welcome Admin!")

    with st.form("upload_form"):
        file = st.file_uploader(
            "Upload CSV File",
            type=["csv"]
        )

        upload = st.form_submit_button("Upload CSV")

        if upload:
            if file is not None:
                try:
                    df = pd.read_csv(file)

                    st.session_state.df = df
                    st.session_state.filename = file.name

                    history = pd.read_csv(HISTORY_FILE)

                    new_record = pd.DataFrame([{
                        "userid": st.session_state.userid,
                        "filename": file.name,
                        "datetime": datetime.now().strftime(
                            "%Y-%m-%d %H:%M:%S"
                        )
                    }])

                    history = pd.concat(
                        [history, new_record],
                        ignore_index=True
                    )

                    history.to_csv(HISTORY_FILE, index=False)

                    st.success("CSV Uploaded Successfully!")

                except Exception as e:
                    st.error(f"Error: {e}")
            else:
                st.warning("Please select a CSV file.")


    if st.session_state.df is not None:

        df = st.session_state.df

        st.subheader("Uploaded CSV Data")
        st.dataframe(df)

        st.subheader("SQL Query")

        st.caption("Use df as the table name. Example: SELECT * FROM df")

        sql = st.text_area(
            "Enter SQL Query",
            value="SELECT * FROM df"
        )

        if st.button("Run Query"):
            try:
                result = ps.sqldf(sql, {"df": df})

                st.subheader("Query Result")
                st.dataframe(result)

            except Exception as e:
                st.error(f"SQL Error: {e}")


elif st.session_state.logged_in and menu == "See History":

    st.title("CSV Upload History")

    history = pd.read_csv(HISTORY_FILE)

    user_history = history[
        history["userid"] == st.session_state.userid
    ]

    if not user_history.empty:
        st.dataframe(user_history)
    else:
        st.info("No upload history found.")


elif st.session_state.logged_in and menu == "Logout":

    st.session_state.logged_in = False
    st.session_state.userid = ""
    st.session_state.df = None
    st.session_state.filename = ""

    st.success("Logged Out Successfully!")
    st.rerun()
