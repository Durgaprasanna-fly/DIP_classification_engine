import joblib
import re

model = joblib.load("dlp_model.pkl")

def classify_text(text):
    # Rule override (strong detection)
    if re.search(r"\b\d{16}\b", text):
        return "Financial Data", "High"

    prediction = model.predict([text])[0]

    if prediction == "financial":
        return "Financial Data", "High"
    elif prediction == "credentials":
        return "Credentials", "High"
    elif prediction == "pii":
        return "PII", "Medium"
    elif prediction == "sensitive":
        return "Confidential", "Medium"
    else:
        return "Non-Sensitive", "Low"