import os
import sys
import streamlit as st

sys.path.insert(0, os.path.dirname(__file__))

from dashboard import dashboard_page
from register_customer import register_customer_page
from product_classifier import product_classifier_page
from sentiment import sentiment_page
from chatbot import chatbot_page
from face_recognition import face_recognition_page
from purchase import purchase_page
from purchase_history import purchase_history_page
from recommendations import recommendation_page
from reviews import review_page

st.set_page_config(
    page_title="Smart Retail AI",
    page_icon="🛍",
    layout="wide"
)

st.sidebar.title("🛍 Smart Retail AI")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Register Customer",
        "Product Classifier",
        "Sentiment Analysis",
        "Chatbot",
        "Face Recognition",
        "Purchase Product",
        "Purchase History",
        "Recommendations",
        "Reviews"
    ]
)

if menu == "Dashboard":
    dashboard_page()

elif menu == "Register Customer":
    register_customer_page()

elif menu == "Product Classifier":
    product_classifier_page()

elif menu == "Sentiment Analysis":
    sentiment_page()

elif menu == "Chatbot":
    chatbot_page()

elif menu == "Face Recognition":
    face_recognition_page()

elif menu == "Purchase Product":
    purchase_page()

elif menu == "Purchase History":
    purchase_history_page()

elif menu == "Recommendations":
    recommendation_page()

elif menu == "Reviews":
    review_page()