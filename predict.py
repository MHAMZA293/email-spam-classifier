"""
predict.py - Predict whether an email is spam or not
Usage:
    python predict.py
    python predict.py "Your custom email text here"
"""

import sys
import re
import pickle

import nltk
from nltk.corpus import stopwords

nltk.download("stopwords", quiet=True)
STOP_WORDS = set(stopwords.words("english"))


# ─────────────────────────────────────────────
# Text cleaner (must match train.py exactly)
# ─────────────────────────────────────────────
def clean_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)
    words = text.split()
    words = [w for w in words if w not in STOP_WORDS and len(w) > 1]
    return " ".join(words)


# ─────────────────────────────────────────────
# Load saved model & vectorizer
# ─────────────────────────────────────────────
def load_artifacts():
    try:
        model      = pickle.load(open("models/spam_model.pkl",  "rb"))
        vectorizer = pickle.load(open("models/vectorizer.pkl", "rb"))
        return model, vectorizer
    except FileNotFoundError:
        print("ERROR: Model not found. Please run train.py first.")
        sys.exit(1)


# ─────────────────────────────────────────────
# Predict a single message
# ─────────────────────────────────────────────
def predict(text: str, model, vectorizer) -> dict:
    cleaned   = clean_text(text)
    vector    = vectorizer.transform([cleaned])
    label     = model.predict(vector)[0]
    proba     = model.predict_proba(vector)[0]

    return {
        "text"       : text,
        "result"     : "SPAM" if label == 1 else "NOT SPAM",
        "confidence" : round(float(max(proba)) * 100, 2),
        "ham_prob"   : round(float(proba[0]) * 100, 2),
        "spam_prob"  : round(float(proba[1]) * 100, 2),
    }


# ─────────────────────────────────────────────
# Demo emails
# ─────────────────────────────────────────────
DEMO_EMAILS = [
    "Congratulations! You have won $5000 cash prize! Claim now!",
    "Hi Hamza, are we meeting tomorrow at 3pm?",
    "FREE iPhone! Click here to claim your reward immediately!",
    "Don't forget to bring your notes to the lecture today",
    "URGENT: Your account will be suspended! Verify your details now!",
    "Can you pick up groceries on the way home please?",
]


def print_result(result: dict):
    bar_len  = 30
    spam_bar = int(result["spam_prob"] / 100 * bar_len)
    ham_bar  = bar_len - spam_bar

    emoji = "🚨" if result["result"] == "SPAM" else "✅"
    print(f"\n{emoji}  Result     : {result['result']}")
    print(f"   Confidence : {result['confidence']}%")
    print(f"   Ham  [{('█' * ham_bar).ljust(bar_len)}] {result['ham_prob']:.1f}%")
    print(f"   Spam [{'█' * spam_bar:<{bar_len}}] {result['spam_prob']:.1f}%")


if __name__ == "__main__":
    model, vectorizer = load_artifacts()

    # If user passed text as argument, predict that
    if len(sys.argv) > 1:
        user_text = " ".join(sys.argv[1:])
        print(f'\nEmail: "{user_text}"')
        result = predict(user_text, model, vectorizer)
        print_result(result)

    # Otherwise run the demo emails
    else:
        print("\n" + "=" * 55)
        print("  SPAM EMAIL CLASSIFIER — Demo Predictions")
        print("=" * 55)
        for email in DEMO_EMAILS:
            print(f'\n📧 Email: "{email[:60]}{"..." if len(email) > 60 else ""}"')
            result = predict(email, model, vectorizer)
            print_result(result)

        print("\n" + "=" * 55)
        print("  To predict your own email:")
        print('  python predict.py "Your email text here"')
        print("=" * 55)
