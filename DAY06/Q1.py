
import streamlit as st
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage

load_dotenv()

st.title(" AI ChatBot")
st.caption("Chat with Groq Cloud or LM Studio Local LLM")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
st.sidebar.title("Settings")
provider = st.sidebar.radio(
    "Select LLM Provider",
    ["Groq", "LM Studio"]
)

st.sidebar.divider()

if st.sidebar.button("Clear Chat History"):
    st.session_state.chat_history = []
    st.rerun()

if provider == "Groq":

    api_key = os.getenv("GROQ")

    if not api_key:
        st.error("GROQ not found in .env file.")
        st.stop()

    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=api_key,
        temperature=0
    )

    st.sidebar.success("Groq Cloud Connected")
else:
    base_url = os.getenv(
        "LM_STUDIO_BASE_URL",
        "http://localhost:1234/v1"
    )

    model_name = os.getenv(
        "LM_STUDIO_MODEL",
        "local-model"
    )

    llm = ChatOpenAI(
        model=model_name,
        base_url=base_url,
        api_key="lm-studio",
        temperature=0
    )
    st.sidebar.success("LM Studio Selected")
for chat in st.session_state.chat_history:
    with st.chat_message(chat["role"]):
        st.markdown(chat["content"])
question = st.chat_input("Ask Anything...")

if question:
    with st.chat_message("user"):
        st.markdown(question)
    st.session_state.chat_history.append({
        "role": "user",
        "content": question
    })

    try:
        messages = []
        for chat in st.session_state.chat_history:
            if chat["role"] == "user":
                messages.append(
                    HumanMessage(content=chat["content"])
                )
            else:
                messages.append(
                    AIMessage(content=chat["content"])
                )
        with st.chat_message("assistant"):
            with st.spinner("Generating response..."):
                response = llm.invoke(messages)
                answer = response.content
                st.markdown(answer)
        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        st.error(f"Error: {str(e)}")
