import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def review_page():

    st.title("⭐ Product Reviews")

    customer_id = st.number_input(
        "Customer ID",
        min_value=1,
        step=1
    )

    product_id = st.number_input(
        "Product ID",
        min_value=1,
        step=1,
        key="product_id_review"
    )

    review = st.text_area(
        "Write Your Review",
        height=150
    )

    if st.button("Submit Review"):

        response = requests.post(
            f"{API_URL}/review",
            json={
                "customer_id": customer_id,
                "product_id": product_id,
                "review_text": review
            }
        )

        if response.status_code == 200:

            result = response.json()

            st.success(result["message"])

            st.write("### AI Sentiment Analysis")

            st.write(f"**Sentiment:** {result['sentiment']}")
            st.write(f"**Confidence:** {result['confidence']}%")

        else:

            st.error("Unable to submit review.")

    st.divider()

    st.subheader("📋 All Reviews")

    try:
        response = requests.get(
            f"{API_URL}/reviews"
        )

        if response.status_code == 200:

            reviews = response.json()

            if len(reviews) == 0:
                st.info("No reviews available.")

            else:
                st.table(reviews)

        else:
            st.error("Unable to fetch reviews.")

    except Exception:
        st.error("Unable to connect to backend API.")