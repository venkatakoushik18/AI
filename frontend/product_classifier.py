import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def product_classifier_page():

    st.title("📦 Product Classifier")

    uploaded_file = st.file_uploader(
        "Upload Product Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        st.image(
            uploaded_file,
            caption="Uploaded Image",
            width="stretch"
        )

        if st.button("Classify Product"):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file,
                    uploaded_file.type
                )
            }

            response = requests.post(
                f"{API_URL}/classify-product",
                files=files
            )

            if response.status_code == 200:

                result = response.json()

                st.success("Prediction Successful!")

                st.write("### Prediction")

                st.write(
                    f"**Prediction:** {result['prediction']}"
                )

                st.write(
                    f"**Confidence:** {result['confidence']}%"
                )

                st.write(
                    f"**Filename:** {result['filename']}"
                )

            else:

                st.error("Prediction Failed")