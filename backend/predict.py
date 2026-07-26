"""
predict.py

Predict whether an email is Spam or Ham

Usage:

python predict.py

or

python predict.py "Congratulations! You won $5000!"
"""

import sys
import re
import warnings
import joblib
import nltk

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

warnings.filterwarnings("ignore")


# -------------------------------------------------
# Download NLTK Resources
# -------------------------------------------------

nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

STOPWORDS = set(stopwords.words("english"))
LEMMATIZER = WordNetLemmatizer()


# -------------------------------------------------
# Load Saved Model
# -------------------------------------------------

def load_model():

    print("Loading trained model...")

    try:

        model = joblib.load("models/spam_model.pkl")

        vectorizer = joblib.load("models/vectorizer.pkl")

        print("Model loaded successfully.\n")

        return model, vectorizer

    except FileNotFoundError:

        print("\nERROR")
        print("Model files not found.")
        print("Run train.py first.\n")

        sys.exit()


# -------------------------------------------------
# Clean Email Text
# -------------------------------------------------

def clean_text(text):

    text = str(text)

    text = text.lower()

    # Remove HTML
    text = re.sub(r"<.*?>", " ", text)

    # Remove URLs
    text = re.sub(r"http\\S+|www\\S+", " ", text)

    # Remove Email Addresses
    text = re.sub(r"\S+@\S+", " ", text)

    # Remove Numbers
    text = re.sub(r"\d+", " ", text)

    # Keep only letters
    text = re.sub(r"[^a-zA-Z]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    words = []

    for word in text.split():

        if word not in STOPWORDS:

            words.append(

                LEMMATIZER.lemmatize(word)

            )

    return " ".join(words)


   # -------------------------------------------------
# Predict Email
# -------------------------------------------------

def predict_email(email, model, vectorizer):

    cleaned_email = clean_text(email)

    vector = vectorizer.transform([cleaned_email])

    prediction = model.predict(vector)[0]


    # ---------------------------------------------
    # Handle Probability
    # ---------------------------------------------

    if hasattr(model, "predict_proba"):

        # Logistic Regression / SVC(probability=True)
        probabilities = model.predict_proba(vector)[0]

        ham_probability = probabilities[0] * 100
        spam_probability = probabilities[1] * 100

        confidence = max(probabilities) * 100


    else:

        # LinearSVC
        score = model.decision_function(vector)[0]


        # Convert decision score to probability-like value
        import math

        spam_probability = (
            1 / (1 + math.exp(-score))
        ) * 100

        ham_probability = 100 - spam_probability


        confidence = max(
            spam_probability,
            ham_probability
        )


    result = {

        "prediction": prediction,

        "label": "SPAM" if prediction == 1 else "HAM",

        "confidence": confidence,

        "ham_probability": ham_probability,

        "spam_probability": spam_probability

    }


    return result

# -------------------------------------------------
# Display Prediction
# -------------------------------------------------

def display_result(result):

    print()

    print("=" * 65)

    if result["prediction"] == 1:

        print("🚨 EMAIL CLASSIFICATION : SPAM")

    else:

        print("✅ EMAIL CLASSIFICATION : HAM")

    print("=" * 65)

    print(f"Prediction        : {result['label']}")

    print(f"Confidence        : {result['confidence']:.2f}%")

    print(f"Ham Probability   : {result['ham_probability']:.2f}%")

    print(f"Spam Probability  : {result['spam_probability']:.2f}%")

    print("=" * 65)


# -------------------------------------------------
# Demo Emails
# -------------------------------------------------

demo_emails = [

    "Congratulations! You have won a FREE iPhone. Click here to claim now.",

    "Dear customer, your account has been suspended. Verify immediately.",

    "Exclusive offer! Lowest mortgage rates available today.",

    "Earn money from home with no investment required.",

    "Meeting has been moved to tomorrow at 10 AM.",

    "Can you send me the assignment before tonight?",

    "Thank you for your purchase. Your receipt is attached.",

    "URGENT! Your PayPal account has been limited. Login now.",

    "Limited time offer! Buy one get one free.",

    "Hi John, let's have lunch tomorrow."

]
# -------------------------------------------------
# Main Program
# -------------------------------------------------

def main():

    model, vectorizer = load_model()

    print("=" * 70)
    print("EMAIL SPAM CLASSIFIER")
    print("=" * 70)

    # If email is passed through command line
    if len(sys.argv) > 1:

        email = " ".join(sys.argv[1:])

        print("\nEmail:\n")
        print(email)

        result = predict_email(
            email,
            model,
            vectorizer
        )

        display_result(result)

        return

    # Show demo predictions
    print("\nDemo Predictions")
    print("-" * 70)

    for index, email in enumerate(demo_emails, start=1):

        print(f"\nExample {index}")
        print("-" * 70)

        print(email)

        result = predict_email(
            email,
            model,
            vectorizer
        )

        display_result(result)

    # Interactive prediction
    print("\n" + "=" * 70)
    print("INTERACTIVE MODE")
    print("=" * 70)
    print("Type an email below.")
    print("Type 'exit' to quit.")

    while True:

        email = input("\nEnter Email: ").strip()

        if email.lower() == "exit":

            print("\nThank you for using Email Spam Classifier.")
            break

        if len(email) == 0:

            print("Please enter some text.")

            continue

        result = predict_email(
            email,
            model,
            vectorizer
        )

        display_result(result)


# -------------------------------------------------
# Entry Point
# -------------------------------------------------

if __name__ == "__main__":

    main()