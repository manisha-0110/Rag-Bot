import streamlit as st
from rag import answer_question


st.set_page_config(
    page_title="EduRAG",
    page_icon="🎓"
)

st.title("🎓 EduRAG")
st.subheader("RAG-Based Educational Chatbot")

st.write(
    "Ask questions based on the educational knowledge base."
)

question = st.chat_input("Ask an educational question...")


if question:

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("Searching knowledge base..."):

            try:
                answer = answer_question(question)
                st.write(answer)

            except Exception as e:
                st.error(f"Error: {e}")