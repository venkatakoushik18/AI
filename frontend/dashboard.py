import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"
API_KEY = "smartretail123"

headers = {
    "x-api-key": API_KEY
}


def dashboard_page():

    st.title("📊 Smart Retail Dashboard")

    response = requests.get(
        f"{API_URL}/dashboard/stats",
        headers=headers
    )

    if response.status_code == 200:

        data = response.json()

        c1, c2, c3 = st.columns(3)

        with c1:
            st.metric("👤 Customers", data["total_customers"])
            st.metric("📦 Products", data["total_products"])

        with c2:
            st.metric("🛒 Purchases", data["total_purchases"])
            st.metric("⭐ Reviews", data["total_reviews"])

        with c3:
            st.metric("😊 Positive", data["positive_reviews"])
            st.metric("😐 Neutral", data["neutral_reviews"])
            st.metric("😞 Negative", data["negative_reviews"])

    else:
        st.error("Unable to connect to FastAPI")