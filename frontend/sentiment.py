import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def sentiment_page():

    st.title("😊 Sentiment Analysis")

    review = st.text_area(
        "Enter Customer Review",
        height=150
    )

    if st.button("Analyze Sentiment"):

        if review.strip() == "":
            st.warning("Please enter a review.")
            return

        response = requests.post(
            f"{API_URL}/analyze-sentiment",
            json={
                "text": review
            }
        )

        if response.status_code == 200:

            result = response.json()

            st.success("Analysis Completed")

            st.write("### Result")

            st.write(
                f"**Sentiment:** {result['sentiment']}"
            )

            st.write(
                f"**Confidence:** {result['confidence']}%"
            )

        else:

            st.error("Sentiment Analysis Failed")