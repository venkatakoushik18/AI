import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from PIL import Image

# Load the trained model only once
model = load_model("app/models/product_classifier.h5")

# Fashion-MNIST class names
CLASS_NAMES = [
    "T-shirt",
    "Trouser",
    "Pullover",
    "Dress",
    "Coat",
    "Sandal",
    "Shirt",
    "Sneaker",
    "Bag",
    "Ankle Boot"
]


def predict_product(image_path):
    """
    Predict product category from an image.
    """

    # Open image
    image = Image.open(image_path)

    # Convert to grayscale first
    image = image.convert("L")

    # Convert grayscale back to RGB
    image = image.convert("RGB")

    # Resize
    image = image.resize((224, 224))

    # Convert to array
    image = np.array(image)

    # Normalize
    image = image / 255.0

    # Add batch dimension
    image = np.expand_dims(image, axis=0)

    # Predict
    prediction = model.predict(image, verbose=0)

    predicted_index = np.argmax(prediction)

    confidence = float(np.max(prediction) * 100)

    return {
        "prediction": CLASS_NAMES[predicted_index],
        "confidence": round(confidence, 2)
    }