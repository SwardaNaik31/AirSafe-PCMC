import streamlit as st
import requests


# =========================================================
# CONFIGURATION
# =========================================================

# For LOCAL testing
API_URL = "https://airsafe-pcmc.onrender.com"

# Later, after Render deployment, change to:
# API_URL = "https://your-render-url.onrender.com"


# =========================================================
# PAGE CONFIGURATION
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


# =========================================================
# LIVE AQI SECTION
# =========================================================

st.divider()

st.header("📡 Live Air Quality")

if st.button(
    "Get Live AQI",
    type="primary"
):

    try:

        response = requests.get(
            f"{API_URL}/live-aqi",
            params={
                "latitude": location["latitude"],
                "longitude": location["longitude"]
            },
            timeout=20
        )

        if response.status_code == 200:

            result = response.json()

            st.session_state.live_data = result

            st.success(
                "Live air-quality data received successfully!"
            )

        else:

            st.error(
                "Unable to get live air-quality data."
            )

    except requests.exceptions.RequestException as e:

        st.error(
            f"Could not connect to FastAPI: {e}"
        )


# =========================================================
# DISPLAY LIVE AQI
# =========================================================

if st.session_state.live_data:

    current = st.session_state.live_data.get(
        "current",
        {}
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "PM2.5",
            current.get("pm2_5", "N/A")
        )

    with col2:

        st.metric(
            "PM10",
            current.get("pm10", "N/A")
        )

    with col3:

        st.metric(
            "NO₂",
            current.get(
                "nitrogen_dioxide",
                "N/A"
            )
        )

    col4, col5, col6 = st.columns(3)

    with col4:

        st.metric(
            "O₃",
            current.get(
                "ozone",
                "N/A"
            )
        )

    with col5:

        st.metric(
            "CO",
            current.get(
                "carbon_monoxide",
                "N/A"
            )
        )

    with col6:

        st.metric(
            "SO₂",
            current.get(
                "sulphur_dioxide",
                "N/A"
            )
        )


# =========================================================
# WEATHER INPUTS
# =========================================================

st.divider()

st.header("🌡️ Environmental Conditions")

st.info(
    "Temperature, humidity and wind speed are currently "
    "entered manually. We can connect these to a weather "
    "API in the next version."
)


col1, col2, col3 = st.columns(3)


with col1:

    temperature = st.number_input(
        "Temperature (°C)",
        min_value=-10.0,
        max_value=60.0,
        value=28.0,
        step=0.5
    )


with col2:

    humidity = st.number_input(
        "Humidity (%)",
        min_value=0.0,
        max_value=100.0,
        value=60.0,
        step=1.0
    )


with col3:

    wind_speed = st.number_input(
        "Wind Speed (km/h)",
        min_value=0.0,
        max_value=100.0,
        value=10.0,
        step=1.0
    )


# =========================================================
# AQI PREDICTION
# =========================================================

st.divider()

st.header("🤖 AQI Risk Prediction")


# Default values
pm25 = 40.0
pm10 = 80.0
no2 = 30.0
o3 = 40.0
co = 500.0


# Use live values if available
if st.session_state.live_data:

    current = st.session_state.live_data.get(
        "current",
        {}
    )

    pm25 = current.get(
        "pm2_5",
        40.0
    )

    pm10 = current.get(
        "pm10",
        80.0
    )

    no2 = current.get(
        "nitrogen_dioxide",
        30.0
    )

    o3 = current.get(
        "ozone",
        40.0
    )

    co = current.get(
        "carbon_monoxide",
        500.0
    )


# Show current values
st.write("### Values used for prediction")


col1, col2, col3, col4, col5 = st.columns(5)


with col1:

    st.metric(
        "PM2.5",
        round(float(pm25), 2)
    )


with col2:

    st.metric(
        "PM10",
        round(float(pm10), 2)
    )


with col3:

    st.metric(
        "NO₂",
        round(float(no2), 2)
    )


with col4:

    st.metric(
        "O₃",
        round(float(o3), 2)
    )


with col5:

    st.metric(
        "CO",
        round(float(co), 2)
    )


# =========================================================
# PREDICT BUTTON
# =========================================================

if st.button(
    "🔮 Predict Air Quality",
    type="primary"
):

    payload = {

        "pm25": float(pm25),

        "pm10": float(pm10),

        "no2": float(no2),

        "o3": float(o3),

        "co": float(co),

        "temperature": float(temperature),

        "humidity": float(humidity),

        "wind_speed": float(wind_speed)
    }


    try:

        response = requests.post(
            f"{API_URL}/predict",
            json=payload,
            timeout=20
        )


        if response.status_code == 200:

            result = response.json()


            st.divider()

            st.subheader(
                "📊 Prediction Result"
            )


            category = result["category"]

            confidence = result["confidence"]

            advice = result["advice"]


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


        else:

            st.error(
                f"FastAPI Error: {response.text}"
            )


    except requests.exceptions.RequestException as e:

        st.error(
            f"Could not connect to FastAPI: {e}"
        )


# =========================================================
# ACTIVITY ADVISOR
# =========================================================

st.divider()

st.header("🏃 Outdoor Activity Advisor")

st.write(
    "Based on the predicted air-quality category, "
    "get a recommendation for your outdoor activity."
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

    payload = {

        "pm25": float(pm25),

        "pm10": float(pm10),

        "no2": float(no2),

        "o3": float(o3),

        "co": float(co),

        "temperature": float(temperature),

        "humidity": float(humidity),

        "wind_speed": float(wind_speed),

        "activity": activity
    }


    try:

        response = requests.post(
            f"{API_URL}/activity-advice",
            json=payload,
            timeout=20
        )


        if response.status_code == 200:

            result = response.json()


            if "error" in result:

                st.error(
                    result["error"]
                )

            else:

                st.divider()

                st.subheader(
                    "🏃 Activity Recommendation"
                )


                col1, col2 = st.columns(2)


                with col1:

                    st.metric(
                        "Activity",
                        result["activity"]
                    )


                with col2:

                    st.metric(
                        "Air Quality",
                        result["category"]
                    )


                recommendation = result[
                    "recommendation"
                ]


                category = result["category"]


                if category == "Good":

                    st.success(
                        f"🟢 {recommendation}"
                    )

                elif category == "Moderate":

                    st.warning(
                        f"🟡 {recommendation}"
                    )

                else:

                    st.error(
                        f"🔴 {recommendation}"
                    )


        else:

            st.error(
                f"FastAPI Error: {response.text}"
            )


    except requests.exceptions.RequestException as e:

        st.error(
            f"Could not connect to FastAPI: {e}"
        )


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "AirSafe PCMC | FastAPI + Machine Learning + Streamlit"
)