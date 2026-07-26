# Email Spam Classifier - Backend

A Machine Learning powered backend API that classifies emails as **Spam** or **Not Spam** using Natural Language Processing (NLP) and Machine Learning techniques.

The backend is built using **Flask** and provides a REST API that loads a pre-trained machine learning model to predict whether an email is spam or legitimate.

The classification model was trained using a publicly available **Kaggle email spam dataset**. The dataset is not included in this repository; only the trained model files and backend API are provided for prediction.

---

## Features

* Spam and Not Spam email classification
* NLP-based text preprocessing
* TF-IDF text vectorization
* Machine Learning model training and evaluation
* Automatic model comparison and selection
* Pre-trained model loading
* Flask REST API
* Real-time email prediction
* Confidence score generation
* CORS support for frontend integration

---

## Machine Learning Workflow

The model training pipeline includes:

1. Loading the Kaggle email spam dataset
2. Cleaning and preprocessing email text
3. Removing unnecessary characters and stopwords
4. Converting text into numerical features using TF-IDF
5. Training multiple classification algorithms
6. Evaluating model performance
7. Selecting the best-performing model
8. Saving the trained model and vectorizer
9. Using the saved model through Flask API

---

## Dataset

The model was trained on a **Kaggle Email Spam Dataset** containing labeled email messages.

Dataset classes:

* **Spam** → Unwanted promotional/scam emails
* **Ham (Not Spam)** → Normal legitimate emails

Note:

* The dataset is used only for training.
* The dataset is not included in this repository.
* The repository contains the trained model files required for prediction.

---

## Technologies Used

### Backend

* Python
* Flask
* Flask-CORS

### Machine Learning

* Scikit-learn
* Pandas
* NumPy
* NLTK

### NLP Techniques

* Text preprocessing
* Tokenization
* Stopword removal
* TF-IDF Vectorization

### Models Tested

* Multinomial Naive Bayes
* Logistic Regression
* Linear Support Vector Machine (LinearSVC)

---

## Backend Project Structure

```text
backend/
│
├── app.py                 # Flask REST API
├── train.py               # Model training pipeline
├── predict.py             # Prediction functions
├── main.py                # Training workflow
│
├── models/
│   ├── model.pkl          # Trained ML model
│   └── vectorizer.pkl     # TF-IDF vectorizer
│
├── requirements.txt       # Dependencies
└── README.md
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/MHAMZA293/email-spam-classifier.git
```

Navigate to backend:

```bash
cd backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Running the Backend

Start Flask server:

```bash
python app.py
```

The API will run at:

```
http://127.0.0.1:5000
```

---

# API Endpoints

## Health Check

### GET

```
/health
```

Example response:

```json
{
    "status": "Backend is running"
}
```

---

## Predict Email

### POST

```
/predict
```

Request:

```json
{
    "email": "Congratulations! You won an iPhone. Click here to claim your prize."
}
```

Response:

```json
{
    "prediction": "Spam",
    "confidence": 0.98
}
```

---

# Frontend Integration

This backend API can be connected with:

* React frontend
* Flutter mobile application
* Any client application supporting REST APIs

Architecture:

```
User Email
     |
     ↓
Frontend Application
     |
     ↓
Flask REST API
     |
     ↓
Machine Learning Model
     |
     ↓
Spam / Not Spam Result
```

---

# Example Prediction

Input:

```
You have won a free iPhone. Click the link now to claim your prize.
```

Output:

```
Prediction: Spam
Confidence: 98%
```

---

# Future Improvements

* Deploy backend using AWS/Render/Railway
* Add deep learning models
* Use transformer-based NLP models (BERT)
* Add email history tracking
* Improve spam detection accuracy
* Add Docker support

---

# Author

**Hamza Khan**

Computer Science Student | Machine Learning Enthusiast | Full Stack Developer
