from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import requests


# --------------------------------------------------
# Create FastAPI application
# --------------------------------------------------

app = FastAPI(
    title="AirSafe PCMC API",
    description="AQI and outdoor activity prediction API",
    version="1.0"
)


# --------------------------------------------------
# CORS
# --------------------------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --------------------------------------------------
# Load ML Model
# --------------------------------------------------

model = joblib.load("model/aqi_model.pkl")


# --------------------------------------------------
# Input Schema - AQI Prediction
# --------------------------------------------------

class AQIInput(BaseModel):
    pm25: float
    pm10: float
    no2: float
    o3: float
    co: float
    temperature: float
    humidity: float
    wind_speed: float


# --------------------------------------------------
# Input Schema - Activity Advice
# --------------------------------------------------

class ActivityInput(BaseModel):
    pm25: float
    pm10: float
    no2: float
    o3: float
    co: float
    temperature: float
    humidity: float
    wind_speed: float
    activity: str


# --------------------------------------------------
# Home API
# --------------------------------------------------

@app.get("/")
def home():
    return {
        "message": "AirSafe PCMC API is running"
    }


# --------------------------------------------------
# Health Check
# --------------------------------------------------

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# --------------------------------------------------
# AQI Prediction API
# --------------------------------------------------

@app.post("/predict")
def predict(data: AQIInput):

    input_data = [[
        data.pm25,
        data.pm10,
        data.no2,
        data.o3,
        data.co,
        data.temperature,
        data.humidity,
        data.wind_speed
    ]]

    # Make prediction
    prediction = model.predict(input_data)[0]

    # Get prediction probabilities
    probabilities = model.predict_proba(input_data)[0]

    # Calculate confidence
    confidence = max(probabilities) * 100

    # Determine category
    if prediction == 0:

        category = "Good"

        advice = (
            "Outdoor activities are generally suitable."
        )

    elif prediction == 1:

        category = "Moderate"

        advice = (
            "Outdoor activities are okay, "
            "but sensitive people should be cautious."
        )

    elif prediction == 2:

        category = "Poor"

        advice = (
            "Consider reducing prolonged "
            "outdoor activity."
        )

    else:

        category = "Very Poor"

        advice = (
            "Avoid strenuous outdoor activities "
            "if possible."
        )

    return {
        "prediction": int(prediction),
        "category": category,
        "confidence": round(confidence, 2),
        "advice": advice
    }


# --------------------------------------------------
# Activity Advice API
# --------------------------------------------------

@app.post("/activity-advice")
def activity_advice(data: ActivityInput):

    input_data = [[
        data.pm25,
        data.pm10,
        data.no2,
        data.o3,
        data.co,
        data.temperature,
        data.humidity,
        data.wind_speed
    ]]

    # Predict AQI category
    prediction = model.predict(input_data)[0]

    # Activity recommendations
    activities = {

        "Running": {
            0: "Good time for running.",
            1: "Light running is okay.",
            2: "Consider indoor exercise.",
            3: "Avoid running outdoors."
        },

        "Walking": {
            0: "Good conditions for walking.",
            1: "Walking is generally okay.",
            2: "Consider a shorter walk.",
            3: "Avoid prolonged outdoor walking."
        },

        "Cycling": {
            0: "Good conditions for cycling.",
            1: "Cycling is okay with caution.",
            2: "Consider indoor cycling.",
            3: "Avoid outdoor cycling."
        },

        "Outdoor Sports": {
            0: "Good conditions for outdoor sports.",
            1: "Moderate caution recommended.",
            2: "Consider indoor sports.",
            3: "Avoid outdoor sports."
        }
    }

    # Convert prediction number to category
    category = [
        "Good",
        "Moderate",
        "Poor",
        "Very Poor"
    ][prediction]

    # Check activity
    if data.activity not in activities:

        return {
            "error": "Invalid activity. Choose Running, Walking, Cycling or Outdoor Sports."
        }

    return {
        "activity": data.activity,
        "category": category,
        "recommendation": activities[
            data.activity
        ][prediction]
    }


# --------------------------------------------------
# Live AQI API
# --------------------------------------------------

@app.get("/live-aqi")
def live_aqi(
    latitude: float = 18.6298,
    longitude: float = 73.7997
):

    # -----------------------------------------
    # Open-Meteo Air Quality API
    # -----------------------------------------

    air_url = (
        "https://air-quality-api.open-meteo.com/v1/air-quality"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&current=pm10,pm2_5,carbon_monoxide,"
        "nitrogen_dioxide,sulphur_dioxide,ozone"
        "&timezone=auto"
    )


    # -----------------------------------------
    # Open-Meteo Weather API
    # -----------------------------------------

    weather_url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&current=temperature_2m,relative_humidity_2m,"
        "wind_speed_10m"
        "&timezone=auto"
    )


    try:

        # Get air-quality data
        air_response = requests.get(
            air_url,
            timeout=15
        )

        # Get weather data
        weather_response = requests.get(
            weather_url,
            timeout=15
        )


        # Check responses
        air_response.raise_for_status()
        weather_response.raise_for_status()


        # Convert to JSON
        air_data = air_response.json()
        weather_data = weather_response.json()


        # -----------------------------------------
        # Return combined response
        # -----------------------------------------

        return {

            "location": {
                "latitude": latitude,
                "longitude": longitude
            },

            "air_quality": air_data.get(
                "current",
                {}
            ),

            "weather": weather_data.get(
                "current",
                {}
            ),

            "timezone": air_data.get(
                "timezone",
                "Asia/Kolkata"
            )
        }


    except requests.exceptions.RequestException as e:

        return {
            "error": str(e)
        }