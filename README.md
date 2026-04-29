# 💳 Credit Card Fraud Detection System

🚀 A complete **Machine Learning + Real-Time Dashboard** project designed to detect fraudulent credit card transactions using advanced analytics and simulation.

---

## 📌 Project Overview

Credit card fraud is a major financial threat in the banking industry. This project builds an **end-to-end fraud detection system** that:

* Detects fraudulent transactions using Machine Learning
* Handles highly imbalanced data
* Simulates real-time transaction streams
* Provides an interactive dashboard for monitoring

---

## 🎯 Problem Statement

* Fraud transactions are extremely rare (imbalanced dataset)
* Fraud patterns are hidden and complex
* Requires real-time detection and fast response

---

## 💡 Solution

This project implements:

* Random Forest ML model
* SMOTE for imbalance handling
* Risk scoring system using probability
* Real-time fraud monitoring dashboard
* Batch processing for large datasets

---

## ⚙️ Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* Streamlit
* Matplotlib
* Joblib

---

## 🔥 Features

### 🧠 Machine Learning

* Fraud detection model using Random Forest
* SMOTE for handling imbalanced data
* Optimized for high recall

---

### 📊 Dashboard (Streamlit)

* Interactive UI
* Risk score visualization
* Fraud probability (%)
* Dark theme dashboard

---

### 📂 Bulk Processing

* Upload CSV for batch fraud detection
* Chunk-based processing (handles large files)
* Progress bar for live feedback

---

### 📡 Real-Time Streaming

* Simulated live transaction stream
* Continuous fraud detection
* Auto-refresh dashboard
* Real-time alerts

---

### 📜 Transaction History

* Stores previous predictions
* Displays transaction logs

---

### 📊 Analytics

* Fraud vs Safe visualization
* Fraud rate calculation

---

## 📁 Project Structure

```
Credit-Card-Fraud-Detection/
│
├── data/
│   └── creditcard.csv
│
├── models/
│   └── fraud_model.pkl
│
├── src/
│   ├── auth.py
│   ├── history.py
│   ├── analytics.py
│   ├── stream.py
│
├── app.py
├── main.py
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run the Project

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/Credit-Card-Fraud-Detection-System.git
cd Credit-Card-Fraud-Detection-System
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run the application

```bash
streamlit run app.py
```

---

### 5️⃣ Open browser

http://localhost:8501

---

## 🔐 Login Credentials

| Role  | Username | Password |
| ----- | -------- | -------- |
| Admin | admin    | admin123 |
| User  | user     | user123  |

---

## 📊 Model Performance

* High recall for fraud detection
* Handles extreme class imbalance
* Probability-based risk scoring

---

## 🧠 Key Learnings

* Handling imbalanced datasets using SMOTE
* Importance of recall in fraud detection
* Real-time ML inference simulation
* Performance optimization using chunk processing
* Building dashboards using Streamlit

---

## 🚀 Future Improvements

* Deploy on cloud (Streamlit Cloud / AWS / Render)
* Add database (PostgreSQL / MongoDB)
* Build API (FastAPI)
* Add explainable AI (feature importance)
* Integrate real-time streaming tools (Kafka)

---

## 📸 Screenshots


* Dashboard UI
* Fraud detection output
* CSV upload results
* Live streaming screen

---

## 🤝 Contribution

Feel free to fork this project and contribute.

## Author

Yuva Karthikeswar Dadisetty

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!


# 🔥 Tags

#MachineLearning #FraudDetection #DataScience #Python #Streamlit #AIProjects #Fintech #MLProjects
