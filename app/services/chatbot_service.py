def chatbot_response(message: str):
    """
    Smart Retail AI Chatbot
    """

    message = message.lower()

    if "hello" in message or "hi" in message:
        return {
            "reply": "Hello! Welcome to Smart Retail AI. How can I help you today?"
        }

    elif "shoe" in message or "shoes" in message:
        return {
            "reply": "We have sports shoes, sneakers, sandals and formal shoes."
        }

    elif "bag" in message:
        return {
            "reply": "We have backpacks, handbags and travel bags."
        }

    elif "discount" in message:
        return {
            "reply": "Current offers include up to 30% off on selected products."
        }

    elif "price" in message:
        return {
            "reply": "Please tell me the product name so I can help you with its price."
        }

    elif "bye" in message:
        return {
            "reply": "Thank you for visiting Smart Retail AI. Have a great day!"
        }

    else:
        return {
            "reply": "Sorry, I couldn't understand your question. Please ask about products, prices or discounts."
        }


# Alias for pipeline compatibility
chat = chatbot_response