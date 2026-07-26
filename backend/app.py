"""
app.py

Flask API for Email Spam Classifier

Endpoints:
GET  /
GET  /health
POST /predict
"""

import os
import time
import re
import joblib

from flask import Flask, request, jsonify
from flask_cors import CORS

# =================================================
# Paths
# =================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "spam_model.pkl"
)

VECTORIZER_PATH = os.path.join(
    BASE_DIR,
    "models",
    "vectorizer.pkl"
)

# =================================================
# Load Model
# =================================================

try:
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)

    print("Model loaded successfully")

except Exception as e:
    print("Error loading model")
    print(e)
    raise

# =================================================
# Flask App
# =================================================

app = Flask(__name__)
CORS(app)

# =================================================
# Home
# =================================================

@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Email Spam Classifier API Running",
        "status": "success"
    })

# =================================================
# Health
# =================================================

@app.route("/health", methods=["GET"])
def health():

    return jsonify({
        "status": "healthy",
        "model": "loaded"
    })

# =================================================
# Prediction
# =================================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        start_time = time.time()

        data = request.get_json()

        if not data:
            return jsonify({
                "error": "Request body missing"
            }), 400

        if "email" not in data:
            return jsonify({
                "error": "email field required"
            }), 400

        email = data["email"]

        if not email.strip():
            return jsonify({
                "error": "Email text cannot be empty"
            }), 400

        # ==========================================
        # Vectorize
        # ==========================================

        email_vector = vectorizer.transform([email])

        # ==========================================
        # Prediction
        # ==========================================

        prediction = model.predict(email_vector)[0]

        result = "Spam" if prediction == 1 else "Not Spam"

        # ==========================================
        # Confidence
        # ==========================================

        confidence = None

        if hasattr(model, "predict_proba"):
            probabilities = model.predict_proba(email_vector)[0]
            confidence = round(max(probabilities) * 100, 2)

        # ==========================================
        # Risk Level
        # ==========================================

        if confidence is None:
            risk = "Unknown"

        elif confidence >= 90:
            risk = "High"

        elif confidence >= 70:
            risk = "Medium"

        else:
            risk = "Low"

        # ==========================================
        # Spam Keywords
        # ==========================================

        spam_words = [
            "free",
            "winner",
            "click",
            "urgent",
            "offer",
            "limited",
            "claim",
            "bonus",
            "cash",
            "money",
            "prize",
            "verify",
            "account",
            "bank",
            "gift",
            "selected",
            "congratulations",
            "buy",
            "discount",
            "exclusive",
            "credit",
            "password"
        ]

        email_lower = email.lower()

        keywords = []

        for word in spam_words:
            if word in email_lower:
                keywords.append(word)

        # ==========================================
        # Counts
        # ==========================================

        links = len(
            re.findall(
                r'https?://|www\.',
                email
            )
        )

        emails = len(
            re.findall(
                r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
                email
            )
        )

        phones = len(
            re.findall(
                r'\+?\d[\d\s-]{7,}',
                email
            )
        )

        words = len(email.split())

        characters = len(email)

        # ==========================================
        # Processing Time
        # ==========================================

        processing_time = round(
            (time.time() - start_time) * 1000,
            2
        )

        # ==========================================
        # Summary
        # ==========================================

        if result == "Spam":

            if keywords:
                summary = (
                    "The email was classified as spam because it contains suspicious "
                    "keywords commonly associated with phishing, scams or promotional messages."
                )
            else:
                summary = (
                    "The email was classified as spam based on patterns learned by the machine learning model."
                )

        else:

            summary = (
                "The email appears legitimate and does not contain significant spam indicators."
            )

        # ==========================================
        # Response
        # ==========================================

        response = {

            "prediction": result,

            "confidence": confidence,

            "processing_time": f"{processing_time} ms",

            "risk": risk,

            "keywords": keywords,

            "links": links,

            "emails": emails,

            "phones": phones,

            "word_count": words,

            "character_count": characters,

            "summary": summary,

            "email": email

        }

        return jsonify(response)

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500

# =================================================
# Run
# =================================================

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )