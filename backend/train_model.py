import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

import joblib
import os


# -------------------------
# Generate demo dataset
# -------------------------

np.random.seed(42)

N = 5000

data = pd.DataFrame({

    "pm25": np.random.uniform(5, 200, N),

    "pm10": np.random.uniform(10, 300, N),

    "no2": np.random.uniform(5, 150, N),

    "o3": np.random.uniform(10, 200, N),

    "co": np.random.uniform(100, 2000, N),

    "temperature": np.random.uniform(15, 40, N),

    "humidity": np.random.uniform(20, 95, N),

    "wind_speed": np.random.uniform(0, 30, N)
})


# -------------------------
# Create target
# -------------------------

def calculate_category(row):

    score = (
        row["pm25"] * 0.45 +
        row["pm10"] * 0.25 +
        row["no2"] * 0.15 +
        row["o3"] * 0.10 +
        row["co"] / 1000 * 5
    )

    if score < 40:
        return 0

    elif score < 80:
        return 1

    elif score < 130:
        return 2

    else:
        return 3


data["category"] = data.apply(calculate_category, axis=1)


# -------------------------
# Features
# -------------------------

X = data[
    [
        "pm25",
        "pm10",
        "no2",
        "o3",
        "co",
        "temperature",
        "humidity",
        "wind_speed"
    ]
]

y = data["category"]


# -------------------------
# Train test split
# -------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)


# -------------------------
# Model
# -------------------------

model = RandomForestClassifier(
    n_estimators=150,
    random_state=42
)

model.fit(X_train, y_train)


# -------------------------
# Evaluation
# -------------------------

predictions = model.predict(X_test)

accuracy = accuracy_score(
    y_test,
    predictions
)

print("Accuracy:", accuracy)

print(
    classification_report(
        y_test,
        predictions
    )
)


# -------------------------
# Save model
# -------------------------

os.makedirs("model", exist_ok=True)

joblib.dump(
    model,
    "model/aqi_model.pkl"
)

print("Model saved successfully!")