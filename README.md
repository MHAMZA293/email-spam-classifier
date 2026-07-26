<div align="center">

#  Email Spam Classifier

###  Machine Learning Powered Email Spam Detection using Flask + React + Scikit-learn

<p align="center">
<img src="https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python"/>
<img src="https://img.shields.io/badge/Flask-API-black?style=for-the-badge&logo=flask"/>
<img src="https://img.shields.io/badge/React-19-61DAFB?style=for-the-badge&logo=react"/>
<img src="https://img.shields.io/badge/Vite-Frontend-646CFF?style=for-the-badge&logo=vite"/>
<img src="https://img.shields.io/badge/Scikit--Learn-ML-orange?style=for-the-badge&logo=scikitlearn"/>
<img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas"/>
<img src="https://img.shields.io/badge/NumPy-Numerical-blue?style=for-the-badge&logo=numpy"/>
<img src="https://img.shields.io/badge/NLTK-NLP-green?style=for-the-badge"/>
<img src="https://img.shields.io/badge/Axios-HTTP-purple?style=for-the-badge"/>
<img src="https://img.shields.io/badge/License-MIT-success?style=for-the-badge"/>
</p>

<p align="center">

An end-to-end Machine Learning web application that classifies emails as **Spam** or **Not Spam** using Natural Language Processing (NLP). The project features a Flask REST API backend and a modern React frontend.

</p>

---

</div>

#  Features

-  Detects Spam and Ham emails instantly
-  Machine Learning powered prediction
-  NLP text preprocessing
-  Trained on Kaggle email spam datasets
-  Fast Flask REST API
-  Modern React + Vite UI
-  Responsive Design
-  Clean project architecture
-  Ready for deployment

---

# 🛠 Tech Stack

| Category | Technologies |
|-----------|-------------|
| Frontend | React, Vite, Axios, CSS |
| Backend | Flask, Flask-CORS |
| Machine Learning | Scikit-learn |
| NLP | NLTK, TF-IDF |
| Data Processing | Pandas, NumPy |
| Language | Python, JavaScript |
| Dataset | Kaggle Email Spam Dataset |

---

# 📂 Project Structure

```text
Email-Spam-Classifier/
│
├── backend/
│   ├── app.py
│   ├── train.py
│   ├── predict.py
│   ├── models/
│   │     ├── spam_model.pkl
│   │     └── vectorizer.pkl
│   └── data/
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
├── screenshots/
├── README.md
└── LICENSE
```

---

#  Machine Learning Pipeline

```text
Email
   │
   ▼
Text Cleaning
   │
   ▼
Tokenization
   │
   ▼
Stopword Removal
   │
   ▼
TF-IDF Vectorization
   │
   ▼
Machine Learning Model
   │
   ▼
Spam / Not Spam
```

---

# ⚙ Installation

## 1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/Email-Spam-Classifier.git
```

```bash
cd Email-Spam-Classifier
```

---

## 2️⃣ Backend

```bash
cd backend
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Flask API

```bash
python app.py
```

Backend runs on

```
http://127.0.0.1:5000
```

---

## 3️⃣ Frontend

```bash
cd frontend
```

Install packages

```bash
npm install
```

Run frontend

```bash
npm run dev
```

Frontend runs on

```
http://localhost:5173
```

---

#  API

## POST /predict

Request

```json
{
  "email":"Congratulations! You won a free iPhone."
}
```

Response

```json
{
  "prediction":"Spam"
}
```

---

#  Screenshots

Create a folder named **screenshots**

```
screenshots/
```

Add

- Home.png
- Spam.png
- ham.png

Example

```markdown
![Home](screenshots/home.png)

![spam](screenshots/spam.png)
```

---

#  Dataset

This project was trained using publicly available **Kaggle Email Spam datasets**.

The dataset contains thousands of real spam and legitimate emails used for supervised machine learning.

---

#  Future Improvements

- User Authentication
- Prediction History
- Email Upload (.txt)
- Drag & Drop Support
- Explainable AI
- Docker Deployment
- Cloud Deployment
- Model Monitoring

---

#  Author

**Hamza Khan**

Computer Science Student

Machine Learning Enthusiast

GitHub

```
https://github.com/YOUR_USERNAME
```

LinkedIn

```
https://linkedin.com/in/YOUR_USERNAME
```

---

#  Support

If you like this project,

 Star the repository

 Fork it

 Report issues

 Suggest new features

---

<div align="center">

### Made with  using Python, Flask, React and Machine Learning

</div>