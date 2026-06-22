import streamlit as st

from app import get_response

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


st.title("LangChain ChatBot")

if st.button("Clear Chat"):
    st.session_state.chat_history = []
    st.rerun()

st.write("A simple Chatbot built using LangChain, Groq and Streamlit")

for message in st.session_state.chat_history:
    
    if message.__class__.__name__ == "HumanMessage":
        with st.chat_message("user"):
            st.write(message.content)

    elif message.__class__.__name__ == "AIMessage":
        with st.chat_message("ai"):
            st.write(message.content)


user_input = st.chat_input(
    "Ask me anything ..."
)

if user_input:

    get_response(
        user_input,
        st.session_state.chat_history
    )

    st.rerun()