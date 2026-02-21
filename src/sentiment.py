import nltk
from nltk.sentiment import SentimentIntensityAnalyzer

# Download lexicon once
nltk.download("vader_lexicon")

sia = SentimentIntensityAnalyzer()

def get_sentiment(text: str) -> str:
    """
    Return sentiment label: Positive, Negative, Neutral
    """
    score = sia.polarity_scores(text)["compound"]

    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"