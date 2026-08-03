from textblob import TextBlob


def analyze_sentiment(text: str):
    """
    Analyze customer review sentiment.
    """

    blob = TextBlob(text)

    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
    elif polarity < 0:
        sentiment = "Negative"
    else:
        sentiment = "Neutral"

    confidence = round(abs(polarity) * 100, 2)

    return {
        "sentiment": sentiment,
        "confidence": confidence
    }