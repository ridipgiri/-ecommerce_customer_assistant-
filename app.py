import streamlit as st
from chatbot.chatbot import chatbot_response

st.set_page_config(
    page_title="AI E-Commerce Assistant",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 AI Customer Support Assistant")
st.caption("Powered by Groq + RAG")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt=st.chat_input("Ask anything about your orders...")

if prompt:

    st.session_state.messages.append(
        {
            "role":"user",
            "content":prompt
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.spinner("Thinking..."):

        response=chatbot_response(prompt)

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":response
        }
    )

    with st.chat_message("assistant"):
        st.markdown(response)