"""
Smart Retail AI Pipeline

Loads all AI models when the application starts.
"""

print("===================================")
print("Loading Smart Retail AI Pipeline...")
print("===================================")

# Face Recognition Model
try:
    from app.services.face_recognition_service import recognizer
    print("[OK] Face Recognition Model Loaded")
except Exception as e:
    print("[X] Face Recognition:", e)

# Product Classification Model
try:
    from app.services.product_classifier_service import model
    print("[OK] Product Classification Model Loaded")
except Exception as e:
    print("[X] Product Classification:", e)

# Chatbot
try:
    from app.services.chatbot_service import chat
    print("[OK] Chatbot Loaded")
except Exception as e:
    print("[X] Chatbot:", e)

# Sentiment Analysis
try:
    from app.services.sentiment_service import analyze_sentiment
    print("[OK] Sentiment Analyzer Loaded")
except Exception as e:
    print("[X] Sentiment:", e)

print("===================================")
print("Smart Retail AI Ready")
print("===================================")