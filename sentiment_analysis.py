# ============================================
# SENTIMENT ANALYSIS PROJECT
# ============================================
# Features Covered:
# 1. Analyze text as Positive, Negative, Neutral
# 2. Detect emotions using NLP
# 3. Apply analysis on Amazon/Social Media/News style datasets
# 4. Understand public opinion trends
# 5. Create visualizations for insights
# ============================================

# ============================================
# INSTALL REQUIRED LIBRARIES
# Run these commands in terminal first:
#
# pip install pandas numpy matplotlib wordcloud seaborn nltk textblob vaderSentiment
#
# ============================================

# ============================================
# IMPORT LIBRARIES
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from wordcloud import WordCloud

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

from textblob import TextBlob
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

import re

# ============================================
# DOWNLOAD NLTK DATA
# ============================================

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
# ============================================
# SAMPLE DATASET
# You can replace this with:
# Amazon reviews
# Twitter data
# News headlines
# ============================================

data = {
    "Review": [
        "This product is amazing and works perfectly!",
        "Worst purchase ever. Totally disappointed.",
        "The delivery was okay and packaging was average.",
        "I absolutely love this phone. Excellent camera quality.",
        "Battery life is terrible and performance is slow.",
        "Customer service was very helpful and friendly.",
        "Not bad, but could be much better.",
        "Fantastic experience. Highly recommended!",
        "I hate this app. It crashes every time.",
        "The movie was fine, nothing special."
    ]
}

df = pd.DataFrame(data)

# ============================================
# TEXT CLEANING FUNCTION
# ============================================

def clean_text(text):
    
    # Convert to lowercase
    text = text.lower()
    
    # Remove URLs
    text = re.sub(r'http\S+', '', text)
    
    # Remove punctuation/numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    
    # Tokenization
    words = word_tokenize(text)
    
    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    words = [word for word in words if word not in stop_words]
    
    return " ".join(words)

# Apply cleaning
df["Cleaned_Review"] = df["Review"].apply(clean_text)

# ============================================
# SENTIMENT ANALYSIS USING TEXTBLOB
# ============================================

def get_sentiment(text):
    
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    
    if polarity > 0:
        return "Positive"
    
    elif polarity < 0:
        return "Negative"
    
    else:
        return "Neutral"

df["Sentiment"] = df["Cleaned_Review"].apply(get_sentiment)

# ============================================
# EMOTION ANALYSIS USING VADER
# ============================================

analyzer = SentimentIntensityAnalyzer()

def emotion_scores(text):
    return analyzer.polarity_scores(text)

df["Scores"] = df["Cleaned_Review"].apply(emotion_scores)

# Extract compound score
df["Compound_Score"] = df["Scores"].apply(lambda x: x['compound'])

# ============================================
# DISPLAY RESULTS
# ============================================

print("\n================ SENTIMENT ANALYSIS RESULTS ================\n")

print(df[["Review", "Sentiment", "Compound_Score"]])

# ============================================
# SENTIMENT COUNT
# ============================================

sentiment_count = df["Sentiment"].value_counts()

print("\nSentiment Counts:\n")
print(sentiment_count)

# ============================================
# VISUALIZATION 1
# SENTIMENT DISTRIBUTION
# ============================================

plt.figure(figsize=(8,5))

sns.countplot(
    x=df["Sentiment"],
    order=df["Sentiment"].value_counts().index
)

plt.title("Sentiment Distribution")
plt.xlabel("Sentiment")
plt.ylabel("Count")

plt.show()

# ============================================
# VISUALIZATION 2
# PIE CHART
# ============================================

plt.figure(figsize=(6,6))

plt.pie(
    sentiment_count,
    labels=sentiment_count.index,
    autopct='%1.1f%%'
)

plt.title("Sentiment Percentage")

plt.show()

# ============================================
# VISUALIZATION 3
# WORD CLOUD
# ============================================

all_words = " ".join(df["Cleaned_Review"])

wordcloud = WordCloud(
    width=800,
    height=400,
    background_color='white'
).generate(all_words)

plt.figure(figsize=(12,6))

plt.imshow(wordcloud, interpolation='bilinear')

plt.axis("off")

plt.title("Most Common Words")

plt.show()

# ============================================
# VISUALIZATION 4
# COMPOUND SCORE GRAPH
# ============================================

plt.figure(figsize=(10,5))

plt.plot(df["Compound_Score"], marker='o')

plt.title("Compound Sentiment Scores")
plt.xlabel("Review Number")
plt.ylabel("Score")

plt.grid(True)

plt.show()

# ============================================
# POSITIVE / NEGATIVE / NEUTRAL FILTER
# ============================================

positive_reviews = df[df["Sentiment"] == "Positive"]

negative_reviews = df[df["Sentiment"] == "Negative"]

neutral_reviews = df[df["Sentiment"] == "Neutral"]

print("\n================ POSITIVE REVIEWS ================\n")
print(positive_reviews["Review"])

print("\n================ NEGATIVE REVIEWS ================\n")
print(negative_reviews["Review"])

print("\n================ NEUTRAL REVIEWS ================\n")
print(neutral_reviews["Review"])

# ============================================
# PUBLIC OPINION INSIGHTS
# ============================================

positive_percentage = (
    len(positive_reviews) / len(df)
) * 100

negative_percentage = (
    len(negative_reviews) / len(df)
) * 100

neutral_percentage = (
    len(neutral_reviews) / len(df)
) * 100

print("\n================ PUBLIC OPINION SUMMARY ================\n")

print(f"Positive Reviews : {positive_percentage:.2f}%")
print(f"Negative Reviews : {negative_percentage:.2f}%")
print(f"Neutral Reviews  : {neutral_percentage:.2f}%")

# ============================================
# SAVE RESULTS TO CSV
# ============================================

df.to_csv("sentiment_analysis_results.csv", index=False)

print("\nResults saved as 'sentiment_analysis_results.csv'")

# ============================================
# END OF PROJECT
# ============================================