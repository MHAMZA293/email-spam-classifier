"""
train.py - Train the Spam Email Classifier
Run: python train.py
"""

import pandas as pd
import numpy as np
import re
import pickle
import os

import nltk
from nltk.corpus import stopwords

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# ─────────────────────────────────────────────
# STEP 1: Download NLTK resources (once)
# ─────────────────────────────────────────────
nltk.download("stopwords", quiet=True)
nltk.download("punkt", quiet=True)

STOP_WORDS = set(stopwords.words("english"))


# ─────────────────────────────────────────────
# STEP 2: Text cleaning function
# ─────────────────────────────────────────────
def clean_text(text: str) -> str:
    """
    Clean a single message:
      1. Lowercase
      2. Remove punctuation & numbers
      3. Remove stop words
      4. Strip extra whitespace
    """
    text = text.lower()
    text = re.sub(r"[^a-z\s]", "", text)          # keep only letters & spaces
    words = text.split()
    words = [w for w in words if w not in STOP_WORDS and len(w) > 1]
    return " ".join(words)


# ─────────────────────────────────────────────
# STEP 3: Load & prepare the dataset
# ─────────────────────────────────────────────
def load_data(path: str = "data/spam.csv") -> pd.DataFrame:
    df = pd.read_csv(path, encoding="latin-1")

    # Keep only the two columns we need
    df = df[["label", "text"]].copy()

    # Encode labels: ham → 0, spam → 1
    df["label"] = df["label"].map({"ham": 0, "spam": 1})

    # Drop any rows where label or text is missing
    df.dropna(inplace=True)

    print(f"Dataset loaded: {len(df)} rows")
    print(f"  ham  (0): {(df['label'] == 0).sum()}")
    print(f"  spam (1): {(df['label'] == 1).sum()}")
    return df


# ─────────────────────────────────────────────
# STEP 4: Train & evaluate
# ─────────────────────────────────────────────
def train_and_evaluate(df: pd.DataFrame):
    # Clean text
    print("\nCleaning text...")
    df["clean_text"] = df["text"].apply(clean_text)

    # TF-IDF vectorization
    print("Converting text to numbers (TF-IDF)...")
    vectorizer = TfidfVectorizer(max_features=3000, ngram_range=(1, 2))
    X = vectorizer.fit_transform(df["clean_text"])
    y = df["label"]

    # Train / test split  (80 / 20)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"\nTrain size: {X_train.shape[0]}  |  Test size: {X_test.shape[0]}")

    # ── Model 1: Naive Bayes ──────────────────
    print("\n" + "=" * 45)
    print("  MODEL 1: Naive Bayes")
    print("=" * 45)
    nb_model = MultinomialNB()
    nb_model.fit(X_train, y_train)
    nb_preds = nb_model.predict(X_test)

    print(f"  Accuracy : {accuracy_score(y_test, nb_preds):.4f}")
    print("\n  Classification Report:")
    print(classification_report(y_test, nb_preds, target_names=["Ham", "Spam"]))
    print("  Confusion Matrix:")
    print(confusion_matrix(y_test, nb_preds))

    # ── Model 2: Logistic Regression ─────────
    print("\n" + "=" * 45)
    print("  MODEL 2: Logistic Regression")
    print("=" * 45)
    lr_model = LogisticRegression(max_iter=1000, random_state=42)
    lr_model.fit(X_train, y_train)
    lr_preds = lr_model.predict(X_test)

    print(f"  Accuracy : {accuracy_score(y_test, lr_preds):.4f}")
    print("\n  Classification Report:")
    print(classification_report(y_test, lr_preds, target_names=["Ham", "Spam"]))
    print("  Confusion Matrix:")
    print(confusion_matrix(y_test, lr_preds))

    # Pick the better model
    nb_acc = accuracy_score(y_test, nb_preds)
    lr_acc = accuracy_score(y_test, lr_preds)
    best_model = nb_model if nb_acc >= lr_acc else lr_model
    best_name  = "Naive Bayes" if nb_acc >= lr_acc else "Logistic Regression"
    print(f"\nBest model: {best_name} ({max(nb_acc, lr_acc):.4f})")

    return best_model, vectorizer


# ─────────────────────────────────────────────
# STEP 5: Save model & vectorizer
# ─────────────────────────────────────────────
def save_artifacts(model, vectorizer):
    os.makedirs("models", exist_ok=True)
    pickle.dump(model,      open("models/spam_model.pkl",  "wb"))
    pickle.dump(vectorizer, open("models/vectorizer.pkl", "wb"))
    print("\nModel saved  → models/spam_model.pkl")
    print("Vectorizer   → models/vectorizer.pkl")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────
if __name__ == "__main__":
    df    = load_data()
    model, vectorizer = train_and_evaluate(df)
    save_artifacts(model, vectorizer)
    print("\nTraining complete!")
