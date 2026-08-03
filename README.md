# Smart Retail AI

An AI-powered retail management system built using **FastAPI, Computer Vision, NLP, and Machine Learning**.

---

## Features

- Product Image Classification
- Face Recognition Customer Identification
- Customer Registration
- AI Chatbot
- Sentiment Analysis
- Product Recommendation System
- Purchase Management
- Purchase History
- Customer Reviews
- Dashboard Statistics
- REST API using FastAPI
- Swagger API Documentation
- MySQL Database

---

## Tech Stack

### Backend
- FastAPI
- Python
- SQLAlchemy
- MySQL

### AI / ML
- TensorFlow
- OpenCV
- TextBlob
- Scikit-learn

### Database
- MySQL

---

## Project Structure

```
app/
│
├── models/
├── routers/
├── services/
├── database.py
├── main.py
├── pipeline.py
│
data/
│
uploads/
│
tests/
│
README.md
requirements.txt
Dockerfile
docker-compose.yml
```

---

## API Endpoints

| Method | Endpoint |
|---------|----------|
| POST | /classify-product |
| POST | /analyze-sentiment |
| POST | /chat |
| POST | /register-customer |
| GET | /recognize-face |
| GET | /recommend-products/{customer_id} |
| POST | /purchase |
| GET | /purchase-history/{customer_id} |
| POST | /review |
| GET | /reviews |
| GET | /dashboard/stats |

---

## Running the Project

```bash
pip install -r requirements.txt

uvicorn app.main:app --reload
```

---

## Swagger

```
http://127.0.0.1:8000/docs
```

---

## Author

Vummadisetty Venkata Koushik

B.Tech Student – VIT Bhopal

AI | Machine Learning | Computer Vision