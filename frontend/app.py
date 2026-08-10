import streamlit as st
import requests


# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "https://airsafe-pcmc.onrender.com"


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
# LIVE DATA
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
            timeout=30
        )

        if response.status_code == 200:

            result = response.json()

            if "error" in result:

                st.error(
                    result["error"]
                )

            else:

                st.session_state.live_data = result

                st.success(
                    "Live air-quality and weather data received!"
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

    air_quality = data.get(
        "air_quality",
        {}
    )

    weather = data.get(
        "weather",
        {}
    )


    # -----------------------------------------------------
    # AIR QUALITY
    # -----------------------------------------------------

    st.subheader("🌫️ Current Air Quality")


    pm25 = air_quality.get(
        "pm2_5",
        0
    )

    pm10 = air_quality.get(
        "pm10",
        0
    )

    no2 = air_quality.get(
        "nitrogen_dioxide",
        0
    )

    o3 = air_quality.get(
        "ozone",
        0
    )

    co = air_quality.get(
        "carbon_monoxide",
        0
    )

    so2 = air_quality.get(
        "sulphur_dioxide",
        0
    )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "PM2.5",
            f"{pm25}"
        )


    with col2:

        st.metric(
            "PM10",
            f"{pm10}"
        )


    with col3:

        st.metric(
            "NO₂",
            f"{no2}"
        )


    col4, col5, col6 = st.columns(3)


    with col4:

        st.metric(
            "O₃",
            f"{o3}"
        )


    with col5:

        st.metric(
            "CO",
            f"{co}"
        )


    with col6:

        st.metric(
            "SO₂",
            f"{so2}"
        )


    # -----------------------------------------------------
    # WEATHER
    # -----------------------------------------------------

    st.subheader("🌡️ Current Weather")


    temperature = weather.get(
        "temperature_2m",
        0
    )

    humidity = weather.get(
        "relative_humidity_2m",
        0
    )

    wind_speed = weather.get(
        "wind_speed_10m",
        0
    )


    col1, col2, col3 = st.columns(3)


    with col1:

        st.metric(
            "Temperature",
            f"{temperature} °C"
        )


    with col2:

        st.metric(
            "Humidity",
            f"{humidity} %"
        )


    with col3:

        st.metric(
            "Wind Speed",
            f"{wind_speed} km/h"
        )


    # -----------------------------------------------------
    # DATA TIME
    # -----------------------------------------------------

    timezone = data.get(
        "timezone",
        "Unknown"
    )

    st.caption(
        f"Location: {location_name} | "
        f"Timezone: {timezone}"
    )


    # =====================================================
    # AQI PREDICTION
    # =====================================================

    st.divider()

    st.header("🤖 AQI Risk Prediction")


    st.write(
        "The following live values will be sent "
        "to the machine-learning model:"
    )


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


    # -----------------------------------------------------
    # PREDICT
    # -----------------------------------------------------

    if st.button(
        "🔮 Predict Air Quality",
        type="primary"
    ):

        prediction_payload = {

            "pm25": float(pm25),

            "pm10": float(pm10),

            "no2": float(no2),

            "o3": float(o3),

            "co": float(co),

            "temperature": float(
                temperature
            ),

            "humidity": float(
                humidity
            ),

            "wind_speed": float(
                wind_speed
            )
        }


        try:

            response = requests.post(
                f"{API_URL}/predict",
                json=prediction_payload,
                timeout=30
            )


            if response.status_code == 200:

                result = response.json()


                st.divider()

                st.subheader(
                    "📊 Prediction Result"
                )


                category = result.get(
                    "category",
                    "Unknown"
                )

                confidence = result.get(
                    "confidence",
                    0
                )

                advice = result.get(
                    "advice",
                    ""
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

                elif category == "Very Poor":

                    st.error(
                        f"🔴 {advice}"
                    )

                else:

                    st.info(
                        advice
                    )


            else:

                st.error(
                    f"Prediction failed: "
                    f"{response.text}"
                )


        except requests.exceptions.RequestException as e:

            st.error(
                f"Could not connect to FastAPI: {e}"
            )


    # =====================================================
    # ACTIVITY ADVISOR
    # =====================================================

    st.divider()

    st.header(
        "🏃 Outdoor Activity Advisor"
    )


    st.write(
        "Get an activity recommendation based "
        "on the current air-quality conditions."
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

            "pm25": float(pm25),

            "pm10": float(pm10),

            "no2": float(no2),

            "o3": float(o3),

            "co": float(co),

            "temperature": float(
                temperature
            ),

            "humidity": float(
                humidity
            ),

            "wind_speed": float(
                wind_speed
            ),

            "activity": activity
        }


        try:

            response = requests.post(
                f"{API_URL}/activity-advice",
                json=activity_payload,
                timeout=30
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


                    result_activity = result.get(
                        "activity",
                        activity
                    )

                    result_category = result.get(
                        "category",
                        "Unknown"
                    )

                    recommendation = result.get(
                        "recommendation",
                        ""
                    )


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


            else:

                st.error(
                    f"Activity advice failed: "
                    f"{response.text}"
                )


        except requests.exceptions.RequestException as e:

            st.error(
                f"Could not connect to FastAPI: {e}"
            )


# =========================================================
# NO DATA MESSAGE
# =========================================================

else:

    st.info(
        "👆 Select a location and click "
        "'Get Live Data' to begin."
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