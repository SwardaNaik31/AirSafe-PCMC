# 🌿 AirSafe PCMC

### Smart Air Quality & Outdoor Activity Prediction System

AirSafe PCMC is a machine-learning-based web application that uses live air-quality and weather data to predict air-quality risk and provide recommendations for outdoor activities.

The project combines **FastAPI, Machine Learning, Open-Meteo, and Streamlit** to create a complete ML-powered web application.

## 🚀 Features

* 📍 Select multiple locations
* 📡 Fetch live air-quality data
* 🌡️ Fetch live weather data
* 🤖 Predict air-quality risk
* 📊 Display prediction confidence
* 🏃 Recommend suitable outdoor activities
* 🔌 FastAPI REST APIs
* 📖 Swagger API documentation
* ☁️ FastAPI deployed on Render
* 🖥️ Streamlit interactive frontend

## 🧠 How It Works

```text
User selects location
        ↓
Streamlit Frontend
        ↓
FastAPI Backend
        ↓
Open-Meteo API
        ↓
Live AQI + Weather Data
        ↓
Machine Learning Model
        ↓
AQI Risk Prediction
        ↓
Activity Recommendation
```

The model classifies air quality into:

* 🟢 Good
* 🟡 Moderate
* 🟠 Poor
* 🔴 Very Poor

Based on the predicted category, the application provides recommendations for **Running, Walking, Cycling, and Outdoor Sports**.

## 🛠️ Tech Stack

* **Frontend:** Streamlit
* **Backend:** FastAPI
* **Machine Learning:** Scikit-learn, Random Forest
* **Data Processing:** Pandas, NumPy
* **External API:** Open-Meteo
* **Model:** Joblib
* **Deployment:** Render
* **Version Control:** GitHub

## 📂 Project Structure

```text
AirSafe-PCMC/
│
├── backend/
│   ├── main.py
│   ├── train_model.py
│   ├── requirements.txt
│   └── model/
│       └── aqi_model.pkl
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
└── README.md
```

## 🔌 API Endpoints

| Method | Endpoint           | Purpose                 |
| ------ | ------------------ | ----------------------- |
| GET    | `/`                | API status              |
| GET    | `/health`          | Health check            |
| GET    | `/live-aqi`        | Live AQI & weather      |
| POST   | `/predict`         | AQI prediction          |
| POST   | `/activity-advice` | Activity recommendation |

## ☁️ Deployment

The FastAPI backend is deployed on **Render**:

```text
https://airsafe-pcmc.onrender.com
```

Swagger documentation:

```text
https://airsafe-pcmc.onrender.com/docs
```

The Streamlit frontend communicates with the deployed FastAPI backend using HTTPS.

## 🎯 Objective

The main objective of this project is to learn how to integrate a **Machine Learning model with FastAPI and Streamlit**, consume live external API data, and deploy the application to the cloud.

## 🔮 Future Improvements

* 📍 Automatic current-location detection
* 🔍 Search any city
* 📊 AQI history and charts
* 📈 AQI forecasting
* 🗺️ Interactive air-quality map
* 🔔 Pollution alerts
* 🗃️ Store historical AQI data

## 👩‍💻 Author

**Swarda Naik**
B.Tech CSE – Artificial Intelligence & Machine Learning
