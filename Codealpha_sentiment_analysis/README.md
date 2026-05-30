# Sentiment Analysis using Python

## Overview

This project performs Sentiment Analysis on textual data using Natural Language Processing (NLP) techniques. It classifies text into Positive, Negative, or Neutral sentiments and provides visual insights through charts and word clouds.

The project can be applied to Amazon reviews, social media posts, customer feedback, news articles, and other text datasets to understand public opinion and trends.

---

## Features

- Text Cleaning and Preprocessing
- Sentiment Classification (Positive, Negative, Neutral)
- Emotion Detection using VADER Sentiment Analyzer
- Public Opinion Analysis
- Word Cloud Generation
- Sentiment Distribution Visualization
- Pie Chart Analysis
- CSV Export of Results

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- NLTK
- TextBlob
- VADER Sentiment
- WordCloud

---

## Installation

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn nltk textblob vaderSentiment wordcloud
```

---

## NLTK Resources

The following NLTK resources are downloaded automatically:

```python
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
```

---

## Project Structure

```
sentiment_analysis_project/
│
├── sentiment_analysis.py
├── sentiment_analysis_results.csv
├── README.md
└── visualizations/
```

---

## Dataset

The project uses sample review data for demonstration purposes.

You can replace the sample dataset with:

- Amazon Product Reviews
- Twitter/X Posts
- Facebook Comments
- News Headlines
- Customer Feedback Data

---

## How to Run

Run the Python script:

```bash
python sentiment_analysis.py
```

---

## Output

The program generates:

### 1. Sentiment Classification

Example:

| Review | Sentiment |
|----------|----------|
| Amazing product | Positive |
| Worst purchase ever | Negative |
| Delivery was okay | Neutral |

### 2. Visualizations

- Sentiment Distribution Chart
- Sentiment Percentage Pie Chart
- Word Cloud
- Compound Sentiment Score Graph

### 3. CSV Export

Results are saved as:

```bash
sentiment_analysis_results.csv
```

---

## Applications

- Customer Review Analysis
- Brand Reputation Monitoring
- Social Media Analytics
- Product Improvement
- Marketing Strategy Development
- Public Opinion Tracking

---

## Future Enhancements

- Real-time Twitter Sentiment Analysis
- Deep Learning Models (LSTM, BERT)
- Dashboard Integration
- Multi-language Sentiment Detection
- Advanced Emotion Recognition

---

## Sample Results

The analysis provides:

- Positive Review Percentage
- Negative Review Percentage
- Neutral Review Percentage
- Overall Public Sentiment Trends

These insights help organizations make data-driven decisions regarding products, services, and marketing campaigns.

---

## Author

Akshitha Uppu

Data Analytics Internship Project