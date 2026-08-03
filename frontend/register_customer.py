import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"


def register_customer_page():

    st.title("👤 Register Customer")

    st.write("Register a new customer. Optionally upload a face photo to enable face recognition.")

    name = st.text_input("Customer Name")

    email = st.text_input("Email")

    phone = st.text_input("Phone Number")

    st.write("---")
    st.subheader("📷 Face Registration (Optional)")
    st.caption(
        "Upload a clear, front-facing photo. This will be used to "
        "recognize the customer via AI face recognition."
    )

    face_image = st.file_uploader(
        "Upload Face Image",
        type=["jpg", "jpeg", "png"],
        help="A clear front-facing photo works best for face recognition."
    )

    if face_image is not None:
        st.image(face_image, caption=f"Face preview for {name or 'customer'}", width=250)

    if st.button("Register Customer", type="primary"):

        if not name or not email:
            st.warning("Please fill in at least Name and Email.")
            return

        if face_image is not None:
            # Register WITH face image
            with st.spinner("Registering customer & training face recognition model..."):
                files = {
                    "file": (
                        face_image.name,
                        face_image.getvalue(),
                        face_image.type
                    )
                }
                data = {
                    "name": name,
                    "email": email,
                    "phone": phone
                }

                response = requests.post(
                    f"{API_URL}/register-customer-with-face",
                    data=data,
                    files=files
                )

            if response.status_code == 200:
                customer = response.json()

                st.success("Customer Registered with Face Successfully!")

                st.write("### Customer Details")
                st.write(f"**Customer ID:** {customer['customer_id']}")
                st.write(f"**Name:** {customer['name']}")
                st.write(f"**Email:** {customer['email']}")

                st.write("### 📷 Face Registration")
                st.write(f"**Face Registered:** ✅ Yes")
                st.write(f"**Image Saved:** `{customer.get('image_saved', 'N/A')}`")

                training = customer.get("training", {})
                if training.get("status") == "success":
                    st.success(
                        f"🧠 Face model retrained — "
                        f"{training.get('total_faces', 0)} face(s) from "
                        f"{training.get('total_people', 0)} person(s)"
                    )
                elif training.get("status") == "warning":
                    st.warning(f"⚠️ {training.get('message', 'No faces detected')}")
                else:
                    st.error(f"❌ Training: {training.get('message', 'Unknown error')}")

            else:
                st.error(f"Registration Failed (status {response.status_code})")
                try:
                    st.json(response.json())
                except Exception:
                    st.write(response.text)

        else:
            # Register WITHOUT face image (original flow)
            data = {
                "name": name,
                "email": email,
                "phone": phone
            }

            response = requests.post(
                f"{API_URL}/register-customer",
                json=data
            )

            if response.status_code == 200:
                customer = response.json()

                st.success("Customer Registered Successfully!")

                st.write("### Customer Details")
                st.write(f"**Customer ID:** {customer['customer_id']}")
                st.write(f"**Name:** {customer['name']}")
                st.write(f"**Email:** {customer['email']}")

                st.info("💡 No face image was uploaded. You can add one later to enable face recognition.")

            else:
                st.error("Registration Failed")