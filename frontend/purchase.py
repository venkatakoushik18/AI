import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def purchase_page():
    st.title("🛒 Purchase Product")

    customer_id = st.number_input(
        "Customer ID",
        min_value=1,
        step=1
    )

    product_id = st.number_input(
        "Product ID",
        min_value=1,
        step=1
    )

    if st.button("Purchase"):

        response = requests.post(
            f"{API_URL}/purchase",
            json={
                "customer_id": customer_id,
                "product_id": product_id
            }
        )

        if response.status_code == 200:

            result = response.json()

            st.success(result["message"])

            st.write("Purchase ID:", result["purchase_id"])

        else:
            st.error("Purchase Failed")