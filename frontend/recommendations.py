import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def recommendation_page():
    st.title("🎯 Product Recommendations")

    customer_id = st.number_input(
        "Customer ID",
        min_value=1,
        step=1
    )

    if st.button("Get Recommendations"):

        response = requests.get(
            f"{API_URL}/recommend-products/{customer_id}"
        )

        if response.status_code == 200:

            result = response.json()

            if "message" in result:
                st.warning(result["message"])

            else:
                st.success(f"Recommendations for {result['customer']}")

                for product in result["recommendations"]:
                    st.write("✅", product)

        else:
            st.error("Unable to fetch recommendations.")