import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

df = pd.read_csv("dataset.csv")

X = df['text']
y = df['label']

pipeline = Pipeline([
    ('tfidf', TfidfVectorizer(ngram_range=(1,2), stop_words='english')),
    ('model', LogisticRegression())
])

pipeline.fit(X, y)

joblib.dump(pipeline, "dlp_model.pkl")

print("✅ Model trained & saved as dlp_model.pkl")