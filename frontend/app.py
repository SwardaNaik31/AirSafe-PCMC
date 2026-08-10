import streamlit as st
import requests


# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "https://airsafe-pcmc.onrender.com"


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AirSafe PCMC",
    page_icon="🌿",
    layout="wide"
)


# =========================================================
# TITLE
# =========================================================

st.title("🌿 AirSafe PCMC")

st.subheader(
    "Smart Air Quality & Outdoor Activity Prediction System"
)

st.write(
    "This application uses FastAPI, Machine Learning, "
    "Open-Meteo and Streamlit."
)


# =========================================================
# LOCATION
# =========================================================

# =========================================================
# LOCATIONS
# =========================================================

locations = {

    "Pimpri-Chinchwad": {
        "latitude": 18.6298,
        "longitude": 73.7997
    },

    "Pune": {
        "latitude": 18.5204,
        "longitude": 73.8567
    },

    "Kolhapur": {
        "latitude": 16.7050,
        "longitude": 74.2433
    },

    "Mumbai": {
        "latitude": 19.0760,
        "longitude": 72.8777
    },

    "Nashik": {
        "latitude": 19.9975,
        "longitude": 73.7898
    },

    "Nagpur": {
        "latitude": 21.1458,
        "longitude": 79.0882
    },

    "Aurangabad": {
        "latitude": 19.8762,
        "longitude": 75.3433
    },

    "Sangli": {
        "latitude": 16.8524,
        "longitude": 74.5815
    },

    "Satara": {
        "latitude": 17.6805,
        "longitude": 74.0183
    },

    "Solapur": {
        "latitude": 17.6599,
        "longitude": 75.9064
    },

    "Thane": {
        "latitude": 19.2183,
        "longitude": 72.9781
    },

    "Navi Mumbai": {
        "latitude": 19.0330,
        "longitude": 73.0297
    },

    "Ahmednagar": {
        "latitude": 19.0948,
        "longitude": 74.7480
    }
}


location_name = st.selectbox(
    "📍 Select Location",
    list(locations.keys())
)

location = locations[location_name]


# =========================================================
# SESSION STATE
# =========================================================

if "live_data" not in st.session_state:
    st.session_state.live_data = None


if "prediction_result" not in st.session_state:
    st.session_state.prediction_result = None


if "activity_result" not in st.session_state:
    st.session_state.activity_result = None


# =========================================================
# GET LIVE DATA
# =========================================================

st.divider()

st.header("📡 Live Air Quality & Weather")


if st.button(
    "🔄 Get Live Data",
    type="primary"
):

    try:

        response = requests.get(
            f"{API_URL}/live-aqi",
            params={
                "latitude": location["latitude"],
                "longitude": location["longitude"]
            },
            timeout=60
        )

        if response.status_code == 200:

            result = response.json()

            if "error" in result:

                st.error(
                    f"API Error: {result['error']}"
                )

                st.session_state.live_data = None

            else:

                st.session_state.live_data = result

                # Clear old predictions when location/data changes
                st.session_state.prediction_result = None
                st.session_state.activity_result = None

                st.success(
                    "✅ Live air-quality and weather data received!"
                )

        else:

            st.error(
                f"FastAPI returned status code "
                f"{response.status_code}"
            )

    except requests.exceptions.RequestException as e:

        st.error(
            f"Could not connect to FastAPI: {e}"
        )


# =========================================================
# DISPLAY LIVE DATA
# =========================================================

if st.session_state.live_data:

    data = st.session_state.live_data


    # -----------------------------------------------------
    # CHECK RESPONSE STRUCTURE
    # -----------------------------------------------------

    if "air_quality" not in data:

        st.error(
            "Air-quality data was not found in the API response."
        )

        st.json(data)

        st.stop()


    if "weather" not in data:

        st.error(
            "Weather data was not found in the API response."
        )

        st.json(data)

        st.stop()


    # -----------------------------------------------------
    # GET AIR QUALITY
    # -----------------------------------------------------

    air_quality = data["air_quality"]

    pm25 = float(
        air_quality["pm2_5"]
    )

    pm10 = float(
        air_quality["pm10"]
    )

    no2 = float(
        air_quality["nitrogen_dioxide"]
    )

    o3 = float(
        air_quality["ozone"]
    )

    co = float(
        air_quality["carbon_monoxide"]
    )

    so2 = float(
        air_quality["sulphur_dioxide"]
    )


    # -----------------------------------------------------
    # GET WEATHER
    # -----------------------------------------------------

    weather = data["weather"]

    temperature = float(
        weather["temperature_2m"]
    )

    humidity = float(
        weather["relative_humidity_2m"]
    )

    wind_speed = float(
        weather["wind_speed_10m"]
    )


    # =====================================================
    # AIR QUALITY DISPLAY
    # =====================================================

    st.subheader("🌫️ Current Air Quality")


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "PM2.5",
            f"{pm25:.2f}"
        )


    with col2:

        st.metric(
            "PM10",
            f"{pm10:.2f}"
        )


    with col3:

        st.metric(
            "NO₂",
            f"{no2:.2f}"
        )


    col4, col5, col6 = st.columns(3)


    with col4:

        st.metric(
            "O₃",
            f"{o3:.2f}"
        )


    with col5:

        st.metric(
            "CO",
            f"{co:.2f}"
        )


    with col6:

        st.metric(
            "SO₂",
            f"{so2:.2f}"
        )


    # =====================================================
    # WEATHER DISPLAY
    # =====================================================

    st.subheader("🌡️ Current Weather")


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Temperature",
            f"{temperature:.1f} °C"
        )


    with col2:

        st.metric(
            "Humidity",
            f"{humidity:.0f} %"
        )


    with col3:

        st.metric(
            "Wind Speed",
            f"{wind_speed:.1f} km/h"
        )


    # =====================================================
    # LOCATION / TIMEZONE
    # =====================================================

    timezone = data.get(
        "timezone",
        "Asia/Kolkata"
    )


    st.caption(
        f"📍 Location: {location_name} | "
        f"🌐 Timezone: {timezone}"
    )


    # =====================================================
    # AQI PREDICTION
    # =====================================================

    st.divider()

    st.header("🤖 AQI Risk Prediction")


    st.write(
        "The live environmental values will be sent "
        "to the machine-learning model."
    )


    # -----------------------------------------------------
    # VALUES USED FOR MODEL
    # -----------------------------------------------------

    col1, col2, col3, col4, col5 = st.columns(5)


    with col1:

        st.metric(
            "PM2.5",
            f"{pm25:.2f}"
        )


    with col2:

        st.metric(
            "PM10",
            f"{pm10:.2f}"
        )


    with col3:

        st.metric(
            "NO₂",
            f"{no2:.2f}"
        )


    with col4:

        st.metric(
            "O₃",
            f"{o3:.2f}"
        )


    with col5:

        st.metric(
            "CO",
            f"{co:.2f}"
        )


    # -----------------------------------------------------
    # PREDICT BUTTON
    # -----------------------------------------------------

    if st.button(
        "🔮 Predict Air Quality",
        type="primary"
    ):

        prediction_payload = {

            "pm25": pm25,

            "pm10": pm10,

            "no2": no2,

            "o3": o3,

            "co": co,

            "temperature": temperature,

            "humidity": humidity,

            "wind_speed": wind_speed
        }


        try:

            response = requests.post(
                f"{API_URL}/predict",
                json=prediction_payload,
                timeout=60
            )


            if response.status_code == 200:

                result = response.json()

                st.session_state.prediction_result = result

                # Clear old activity recommendation
                st.session_state.activity_result = None

            else:

                st.error(
                    f"Prediction failed: {response.text}"
                )


        except requests.exceptions.RequestException as e:

            st.error(
                f"Could not connect to FastAPI: {e}"
            )


    # -----------------------------------------------------
    # DISPLAY PREDICTION
    # -----------------------------------------------------

    if st.session_state.prediction_result:

        result = st.session_state.prediction_result

        category = result["category"]

        confidence = result["confidence"]

        advice = result["advice"]


        st.subheader(
            "📊 Prediction Result"
        )


        col1, col2 = st.columns(2)


        with col1:

            st.metric(
                "Risk Category",
                category
            )


        with col2:

            st.metric(
                "Confidence",
                f"{confidence}%"
            )


        if category == "Good":

            st.success(
                f"🟢 {advice}"
            )

        elif category == "Moderate":

            st.warning(
                f"🟡 {advice}"
            )

        elif category == "Poor":

            st.error(
                f"🟠 {advice}"
            )

        else:

            st.error(
                f"🔴 {advice}"
            )


    # =====================================================
    # OUTDOOR ACTIVITY ADVISOR
    # =====================================================

    st.divider()

    st.header(
        "🏃 Outdoor Activity Advisor"
    )


    st.write(
        "Get a recommendation based on the current "
        "air-quality conditions."
    )


    activity = st.selectbox(
        "🏃 What are you planning to do?",
        [
            "Running",
            "Walking",
            "Cycling",
            "Outdoor Sports"
        ]
    )


    if st.button(
        "💡 Get Activity Advice",
        type="primary"
    ):

        activity_payload = {

            "pm25": pm25,

            "pm10": pm10,

            "no2": no2,

            "o3": o3,

            "co": co,

            "temperature": temperature,

            "humidity": humidity,

            "wind_speed": wind_speed,

            "activity": activity
        }


        try:

            response = requests.post(
                f"{API_URL}/activity-advice",
                json=activity_payload,
                timeout=60
            )


            if response.status_code == 200:

                result = response.json()

                st.session_state.activity_result = result

            else:

                st.error(
                    f"Activity advice failed: "
                    f"{response.text}"
                )


        except requests.exceptions.RequestException as e:

            st.error(
                f"Could not connect to FastAPI: {e}"
            )


    # -----------------------------------------------------
    # DISPLAY ACTIVITY RESULT
    # -----------------------------------------------------

    if st.session_state.activity_result:

        result = st.session_state.activity_result


        if "error" in result:

            st.error(
                result["error"]
            )

        else:

            st.subheader(
                "🏃 Activity Recommendation"
            )


            result_activity = result["activity"]

            result_category = result["category"]

            recommendation = result["recommendation"]


            col1, col2 = st.columns(2)


            with col1:

                st.metric(
                    "Activity",
                    result_activity
                )


            with col2:

                st.metric(
                    "Air Quality",
                    result_category
                )


            if result_category == "Good":

                st.success(
                    f"🟢 {recommendation}"
                )

            elif result_category == "Moderate":

                st.warning(
                    f"🟡 {recommendation}"
                )

            else:

                st.error(
                    f"🔴 {recommendation}"
                )


# =========================================================
# NO LIVE DATA
# =========================================================

else:

    st.info(
        "👆 Select a location and click "
        "'🔄 Get Live Data' to start."
    )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "AirSafe PCMC | "
    "FastAPI + Machine Learning + "
    "Open-Meteo + Streamlit"
)