import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

def face_recognition_page():
    st.title("😊 Face Recognition")

    st.write(
        "Upload a face photo to identify the customer. "
        "The AI will match it against all registered customer faces."
    )

    image = st.file_uploader(
        "Upload Face Image",
        type=["jpg", "jpeg", "png"]
    )

    if image is not None:

        st.image(image, caption="Uploaded Face", width=300)

        if st.button("🔍 Recognize Customer", type="primary"):

            with st.spinner("Running face detection & recognition..."):
                files = {
                    "file": (
                        image.name,
                        image.getvalue(),
                        image.type
                    )
                }

                response = requests.post(
                    f"{API_URL}/recognize-face-image",
                    files=files
                )

            if response.status_code == 200:

                result = response.json()

                if "error" in result:
                    st.error(f"❌ {result['error']}")
                else:
                    total = result.get("total_detected", 0)
                    st.info(f"🔎 Detected **{total}** face(s) in the image")

                    faces = result.get("faces", [])

                    for i, face in enumerate(faces):
                        status = face.get("status", "unknown")
                        name = face.get("name", "Unknown")
                        cust_id = face.get("customer_id")
                        confidence = face.get("confidence", 0)

                        if status == "recognized":
                            st.success(
                                f"✅ **Face {i+1}:** Recognized as **{name}** "
                                f"(Customer ID: #{cust_id}) — "
                                f"Confidence: {confidence}%"
                            )
                        elif status == "face_matched_but_not_in_db":
                            st.warning(
                                f"⚠️ **Face {i+1}:** Matched face label '{name}' "
                                f"but customer not found in database."
                            )
                        else:
                            st.error(
                                f"❓ **Face {i+1}:** Unknown person "
                                f"(Confidence: {confidence}%)"
                            )
            else:
                st.error(f"Recognition Failed (status {response.status_code})")