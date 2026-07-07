"""
sentiment_analysis.py
Reusable TextBlob sentiment analysis helpers for the inventory dashboard.
"""

from textblob import TextBlob
import pandas as pd


def get_sentiment_score(text: str) -> float:
    """Returns polarity score between -1 (negative) and +1 (positive)."""
    if not isinstance(text, str) or not text.strip():
        return 0.0
    return TextBlob(text).sentiment.polarity


def get_subjectivity_score(text: str) -> float:
    """Returns subjectivity score between 0 (objective) and 1 (subjective)."""
    if not isinstance(text, str) or not text.strip():
        return 0.0
    return TextBlob(text).sentiment.subjectivity


def classify_sentiment(polarity: float) -> str:
    """Buckets a polarity score into Positive / Neutral / Negative."""
    if polarity > 0.1:
        return "Positive"
    elif polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"


def enrich_dataframe_with_sentiment(df: pd.DataFrame, text_column: str) -> pd.DataFrame:
    """
    Adds Sentiment Polarity, Sentiment Subjectivity, and Sentiment Label
    columns to a dataframe based on a given text column.
    """
    df = df.copy()
    df["Sentiment Polarity"] = df[text_column].apply(get_sentiment_score)
    df["Sentiment Subjectivity"] = df[text_column].apply(get_subjectivity_score)
    df["Sentiment Label"] = df["Sentiment Polarity"].apply(classify_sentiment)
    return df
