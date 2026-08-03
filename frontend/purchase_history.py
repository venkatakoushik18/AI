import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def purchase_history_page():
    st.title("📜 Purchase History")

    customer_id = st.number_input(
        "Customer ID",
        min_value=1,
        step=1
    )

    if st.button("Get History"):

        response = requests.get(
            f"{API_URL}/purchase-history/{customer_id}"
        )

        if response.status_code == 200:

            history = response.json()

            if "message" in history:
                st.warning(history["message"])

            elif len(history.get("purchases", [])) == 0:
                st.warning("No purchase history found.")

            else:
                st.success(f"Purchase History for {history['customer']}")

                st.table(history["purchases"])

        else:
            st.error("Unable to fetch purchase history.")