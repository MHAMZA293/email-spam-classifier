# Email Spam Classifier - Frontend

A modern web interface for the **Email Spam Classifier** Machine Learning project.

This frontend allows users to enter email content and receive real-time predictions from the backend Flask API. The application communicates with the trained machine learning model through REST API requests and displays whether the email is **Spam** or **Not Spam** with confidence information.

---

# Features

* Clean and responsive user interface
* Email text input for prediction
* Real-time spam classification
* Flask API integration
* Loading state during prediction
* Displays prediction result
* Displays confidence score
* Error handling for API failures
* Modern React component-based architecture

---

# Technologies Used

## Frontend

* React.js
* Vite
* JavaScript
* CSS

## API Communication

* Axios
* REST API

## Backend

* Flask
* Python
* Machine Learning Model

---

# Application Workflow

The frontend follows this workflow:

```text
User enters email text
          |
          ↓
React Frontend
          |
          ↓
Axios API Request
          |
          ↓
Flask Backend API
          |
          ↓
Machine Learning Model
          |
          ↓
Prediction Result
          |
          ↓
Display Spam / Not Spam
```

---

# Project Structure

```text
frontend/
│
├── src/
│   │
│   ├── App.jsx          # Main application component
│   ├── main.jsx         # React entry point
│   ├── App.css          # Styling
│   └── assets/          # Images and static files
│
├── public/
│
├── package.json         # Project dependencies
├── vite.config.js       # Vite configuration
└── README.md
```

---

# Installation

Clone the repository:

```bash
git clone https://github.com/MHAMZA293/email-spam-classifier.git
```

Navigate to frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

---

# Running the Application

Start the development server:

```bash
npm run dev
```

The application will run on:

```text
http://localhost:5173
```

---

# Backend Connection

The frontend communicates with the Flask backend API.

Backend URL:

```text
http://127.0.0.1:5000
```

Example API request:

```javascript
axios.post(
    "http://127.0.0.1:5000/predict",
    {
        email: emailText
    }
);
```

---

# Example Usage

Enter an email:

```text
Congratulations! You won a free iPhone.
Click the link to claim your prize.
```

Result:

```text
Prediction: Spam

Confidence: 98%
```

---

# Screenshots

Add application screenshots here:

```text
screenshots/
```

Example:

* Home page
* Email prediction result
* Spam detection output

---

# Environment Configuration

If your backend URL changes, update the API URL in your React code:

Example:

```javascript
const API_URL = "http://127.0.0.1:5000";
```

For production deployment, replace it with your deployed backend URL.

---

# Future Improvements

* Add user authentication
* Add prediction history
* Improve UI/UX design
* Add dark mode
* Deploy frontend on Netlify/Vercel
* Add email file upload support
* Add dashboard with spam statistics

---

# Author

**Hamza Khan**

Computer Science Student | Machine Learning Enthusiast | Full Stack Developer
