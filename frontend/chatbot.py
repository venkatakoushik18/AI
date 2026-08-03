import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

def chatbot_page():
    st.title("🤖 Retail Chatbot")

    question = st.text_input("Ask a question")

    if st.button("Send"):
        response = requests.post(
            f"{API_URL}/chat",
            json={
                "message": question
            }
        )

        if response.status_code == 200:
            result = response.json()

            st.success("Response")

            st.write(result["reply"])
        else:
            st.error("Chatbot failed.")