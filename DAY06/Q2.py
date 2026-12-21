
import os
import re
import streamlit as st
import pandas as pd
import pandasql as ps

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

load_dotenv()

LLM = "groq:openai/gpt-oss-20b"
API_KEY = os.getenv("GROQ")

st.title(" CSV AI Analyzer")
st.write("Upload a CSV file and ask questions using natural language.")

if not API_KEY:
    st.error("GROQ_API_KEY not found. Please check your .env file.")
    st.stop()

llm = init_chat_model(
    model=LLM,
    api_key=API_KEY
)

if "df" not in st.session_state:
    st.session_state.df = None

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

st.sidebar.header("Upload CSV File")

uploaded_file = st.sidebar.file_uploader(
    "Choose CSV file",
    type=["csv"]
)

if uploaded_file is not None:

    if st.session_state.get("filename") != uploaded_file.name:

        try:
            df = pd.read_csv(uploaded_file)

            st.session_state.df = df
            st.session_state.filename = uploaded_file.name
            st.session_state.chat_history = []

        except Exception as e:
            st.error(f"Error reading CSV: {e}")

if st.session_state.df is not None:
    df = st.session_state.df
    st.success("CSV file uploaded successfully!")

    st.subheader("Dataset Information")
    col1, col2 = st.columns(2)
    col1.metric("Total Rows", df.shape[0])
    col2.metric("Total Columns", df.shape[1])
    st.subheader(" CSV Data")
    st.dataframe(df, use_container_width=True)
    st.subheader(" CSV Schema")

    schema = pd.DataFrame({
        "Column Name": df.columns,
        "Data Type": df.dtypes.astype(str).values
    })

    st.dataframe(schema, use_container_width=True)

    st.divider()
    st.subheader("Ask Questions About Your Data")
    for chat in st.session_state.chat_history:
        with st.chat_message(chat["role"]):
            st.markdown(chat["content"])
            if chat.get("sql"):
                st.code(chat["sql"], language="sql")
            if chat.get("result") is not None:
                st.dataframe(
                    chat["result"],
                    use_container_width=True
                )

    question = st.chat_input("Ask anything about your CSV data...")

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            try:
                prompt = f"""
                You are an SQLite database expert.

                Write an SQL query to answer the user's question.

                Table name: data

                Schema:
                {df.dtypes.to_string()}

                User Question: {question}

                Instructions:
                - Generate only a valid SQLite SELECT query.
                - Use the table name data.
                - Do not use INSERT, UPDATE, DELETE, DROP,
                  ALTER, CREATE, PRAGMA or other modifying commands.
                - Do not use markdown code fences.
                - Return SQL query only.
                - If you cannot generate a query, output ERROR.
                """

                with st.spinner("Generating SQL query..."):

                    sql_response = llm.invoke(prompt)
                    sql = sql_response.content.strip()

                sql = re.sub(r"^```(?:sql)?\s*", "", sql,
                             flags=re.IGNORECASE)
                sql = re.sub(r"\s*```$", "", sql)

                normalized_sql = sql.strip().rstrip(";").strip()
                upper_sql = normalized_sql.upper()

                if (
                    upper_sql == "ERROR"
                    or not re.match(r"^(SELECT|WITH)\b", upper_sql)
                    or ";" in normalized_sql
                    or re.search(
                        r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|"
                        r"PRAGMA|ATTACH|DETACH|REPLACE)\b",
                        upper_sql
                    )
                ):
                    st.error("Unable to generate a safe SELECT query.")
                    st.stop()

                st.subheader("Generated SQL Query")
                st.code(normalized_sql, language="sql")

                with st.spinner("Executing SQL query..."):

                    result = ps.sqldf(
                        normalized_sql,
                        {"data": df}
                    )

                st.subheader("Query Result")

                st.dataframe(
                    result,
                    use_container_width=True
                )

                explanation_prompt = f"""
                You are a helpful data analyst.

                Explain the following SQL result in simple English.

                User Question:
                {question}

                SQL Query:
                {normalized_sql}

                Query Result:
                {result.head(50).to_string(index=False)}

                Total result rows: {len(result)}

                Instructions:
                - Use simple English.
                - Explain what the result means.
                - Mention important observations.
                - Do not invent information.
                """

                with st.spinner("Explaining the result..."):

                    explanation = llm.invoke(
                        explanation_prompt
                    ).content

                st.subheader("Explanation")
                st.write(explanation)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": explanation,
                    "sql": normalized_sql,
                    "result": result
                })

            except Exception as e:
                st.error(f"Error: {str(e)}")

else:

    st.info("👈 Upload a CSV file from the sidebar to get started.")
