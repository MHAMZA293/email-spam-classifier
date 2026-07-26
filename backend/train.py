"""
train.py

Email Spam Classifier Training

Models:
- Multinomial Naive Bayes
- Logistic Regression
- Linear SVM

Dataset:
- completeSpamAssassin.csv
- enronSpamSubset.csv
- lingSpam.csv
"""


import os
import re
import joblib
import warnings

import nltk
import pandas as pd


from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


from sklearn.model_selection import train_test_split

from sklearn.feature_extraction.text import TfidfVectorizer


from sklearn.naive_bayes import MultinomialNB

from sklearn.linear_model import LogisticRegression

from sklearn.svm import LinearSVC


from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)


warnings.filterwarnings("ignore")



# =================================================
# NLTK Resources
# =================================================


print("Downloading NLTK resources...")


nltk.download(
    "stopwords",
    quiet=True
)

nltk.download(
    "wordnet",
    quiet=True
)

nltk.download(
    "omw-1.4",
    quiet=True
)


STOPWORDS = set(
    stopwords.words("english")
)


LEMMATIZER = WordNetLemmatizer()



# =================================================
# Text Cleaning
# =================================================


def clean_text(text):

    text = str(text)


    text = text.lower()


    # Remove HTML
    text = re.sub(
        r"<.*?>",
        " ",
        text
    )


    # Remove URLs
    text = re.sub(
        r"http\S+|www\S+",
        " ",
        text
    )


    # Remove emails
    text = re.sub(
        r"\S+@\S+",
        " ",
        text
    )


    # Keep letters and numbers
    text = re.sub(
        r"[^a-zA-Z0-9]",
        " ",
        text
    )


    # Remove extra spaces
    text = re.sub(
        r"\s+",
        " ",
        text
    )



    words = []


    for word in text.split():


        if word not in STOPWORDS:


            word = LEMMATIZER.lemmatize(word)


            words.append(word)



    return " ".join(words)




# =================================================
# Load Dataset
# =================================================


def load_dataset():


    print("=" * 60)

    print("Loading datasets...")

    print("=" * 60)



    df1 = pd.read_csv(
        "data/completeSpamAssassin.csv"
    )


    df2 = pd.read_csv(
        "data/enronSpamSubset.csv"
    )


    df3 = pd.read_csv(
        "data/lingSpam.csv"
    )



    df = pd.concat(
        [
            df1,
            df2,
            df3
        ],
        ignore_index=True
    )



    print(
        f"Total rows before cleaning : {len(df)}"
    )



    df = df[
        [
            "Body",
            "Label"
        ]
    ]



    df.columns = [
        "text",
        "label"
    ]



    df.dropna(
        inplace=True
    )



    df.drop_duplicates(
        subset="text",
        inplace=True
    )



    print(
        f"Rows after cleaning : {len(df)}"
    )


    print("\nClass Distribution")

    print(
        df["label"].value_counts()
    )



    print("\nCleaning text...")


    df["text"] = df["text"].apply(
        clean_text
    )


    return df

    # =================================================
# TF-IDF Feature Extraction
# =================================================


def prepare_data(df):


    print("\nCreating TF-IDF features...")


    vectorizer = TfidfVectorizer(

        max_features=10000,

        ngram_range=(1, 2),

        stop_words="english"

    )



    X = vectorizer.fit_transform(
        df["text"]
    )


    y = df["label"]



    X_train, X_test, y_train, y_test = train_test_split(

        X,

        y,

        test_size=0.20,

        random_state=42,

        stratify=y

    )



    print(
        f"Training samples : {X_train.shape[0]}"
    )


    print(
        f"Testing samples  : {X_test.shape[0]}"
    )


    print(
        f"Vocabulary size  : {len(vectorizer.vocabulary_)}"
    )



    return (

        X_train,

        X_test,

        y_train,

        y_test,

        vectorizer

    )





# =================================================
# Train Models
# =================================================


def train_models(

        X_train,

        X_test,

        y_train,

        y_test

):


    print("\n")

    print("=" * 60)

    print("Training Machine Learning Models")

    print("=" * 60)




    models = {



        "Multinomial Naive Bayes":

            MultinomialNB(),




        "Logistic Regression":

            LogisticRegression(

                max_iter=1000,

                random_state=42,

                class_weight="balanced"

            ),




        "Linear SVM":

            LinearSVC(

                random_state=42

            )

    }




    results = []



    best_model = None

    best_name = None

    best_f1 = 0




    for name, model in models.items():



        print("\n")

        print("=" * 60)

        print(name)

        print("=" * 60)



        # Train

        model.fit(

            X_train,

            y_train

        )



        # Prediction

        predictions = model.predict(

            X_test

        )




        # Metrics

        accuracy = accuracy_score(

            y_test,

            predictions

        )



        precision = precision_score(

            y_test,

            predictions,

            zero_division=0

        )



        recall = recall_score(

            y_test,

            predictions,

            zero_division=0

        )



        f1 = f1_score(

            y_test,

            predictions,

            zero_division=0

        )




        print(
            f"Accuracy : {accuracy:.4f}"
        )


        print(
            f"Precision: {precision:.4f}"
        )


        print(
            f"Recall   : {recall:.4f}"
        )


        print(
            f"F1 Score : {f1:.4f}"
        )



        print("\nClassification Report\n")



        print(

            classification_report(

                y_test,

                predictions,

                target_names=[

                    "Ham",

                    "Spam"

                ]

            )

        )



        print("Confusion Matrix")



        print(

            confusion_matrix(

                y_test,

                predictions

            )

        )





        results.append({


            "Model": name,


            "Accuracy": accuracy,


            "Precision": precision,


            "Recall": recall,


            "F1": f1


        })




        # -----------------------------------------
        # Select best model
        # Prefer Logistic Regression if very close
        # -----------------------------------------


        if (

            f1 > best_f1

            or

            (

                name == "Logistic Regression"

                and

                f1 >= best_f1 - 0.01

            )

        ):


            best_f1 = f1

            best_model = model

            best_name = name





    results_df = pd.DataFrame(

        results

    )



    results_df = results_df.sort_values(

        by="F1",

        ascending=False

    )



    print("\n")

    print("=" * 70)

    print("MODEL COMPARISON")

    print("=" * 70)



    print(

        results_df.to_string(

            index=False

        )

    )



    print("\n")

    print("=" * 70)

    print(
        f"Best Model : {best_name}"
    )

    print(
        f"Best F1 Score : {best_f1:.4f}"
    )

    print("=" * 70)



    return (

        best_model,

        best_name,

        results_df

    )

    # =================================================
# Save Model
# =================================================


def save_model(

        model,

        vectorizer,

        results_df

):


    print("\nSaving model...")


    os.makedirs(

        "models",

        exist_ok=True

    )



    # Save trained model

    joblib.dump(

        model,

        "models/spam_model.pkl"

    )



    # Save TF-IDF vectorizer

    joblib.dump(

        vectorizer,

        "models/vectorizer.pkl"

    )



    # Save comparison results

    results_df.to_csv(

        "models/model_results.csv",

        index=False

    )



    print(
        "✓ Model saved      : models/spam_model.pkl"
    )


    print(
        "✓ Vectorizer saved : models/vectorizer.pkl"
    )


    print(
        "✓ Results saved    : models/model_results.csv"
    )





# =================================================
# Main Function
# =================================================


def main():


    print("=" * 70)

    print("EMAIL SPAM CLASSIFIER")

    print("Training Machine Learning Model")

    print("=" * 70)



    # Load dataset

    df = load_dataset()



    print("\nDataset Preview\n")


    print(
        df.head()
    )



    print("\nDataset Shape")


    print(
        df.shape
    )




    # Prepare data


    (

        X_train,

        X_test,

        y_train,

        y_test,

        vectorizer

    ) = prepare_data(df)





    # Train models


    (

        best_model,

        best_name,

        results_df

    ) = train_models(


        X_train,

        X_test,

        y_train,

        y_test


    )





    # Save best model


    save_model(

        best_model,

        vectorizer,

        results_df

    )





    print("\n")

    print("=" * 70)

    print("TRAINING COMPLETED SUCCESSFULLY")

    print("=" * 70)



    print(
        f"\nBest Model : {best_name}"
    )



    print("\nGenerated Files")


    print(
        """
models/
 ├── spam_model.pkl
 ├── vectorizer.pkl
 └── model_results.csv
        """
    )



    print("\nYou can now run:")


    print(
        "python predict.py"
    )





# =================================================
# Entry Point
# =================================================


if __name__ == "__main__":

    main()