
import streamlit as st
import pandas as pd

st.title("Take a Python File from User and Display")
st.header("Display Python File in Tabular Format")
st.subheader("Upload the Python File")

file = st.file_uploader("Upload any Python file", type=["py"])

if file:
    content = file.read().decode("utf-8")

    lines = content.splitlines()

    df = pd.DataFrame({
        "Line Number": range(1, len(lines) + 1),
        "Python Code": lines
    })

    st.write(df)
