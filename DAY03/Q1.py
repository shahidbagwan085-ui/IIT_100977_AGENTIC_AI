
import streamlit as st
import pandas as pd
import pandasql as ps

st.title("CSV Data Explorer using SQL")
st.subheader("Process any CSV data using SQL queries")

file = st.file_uploader("Upload any CSV File", type=["csv"])

if file:
    df = pd.read_csv(file)

    st.subheader("Uploaded CSV Data")
    st.dataframe(df)

    sql = st.chat_input("Enter SQL query")

    if sql:
        try:
            result = ps.sqldf(sql, {"df": df})

            st.subheader("SQL Query Result")
            st.dataframe(result)

        except Exception as e:
            st.error(f"SQL Error: {e}")
