from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Diabetes Risk Prediction API")

# Izinkan akses dari Frontend Vue.js
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model hasil pruning & scaler dari Part 2
model = joblib.load("diabetes_model.pkl")
scaler = joblib.load("scaler.pkl")

class PatientInput(BaseModel):
    pregnancies: float
    glucose: float
    blood_pressure: float
    skin_thickness: float
    insulin: float
    bmi: float
    pedigree: float
    age: float

@app.get("/")
def read_root():
    return {"status": "online", "model": "Random Forest Classifier (Pruned)"}

@app.post("/predict")
def predict_diabetes(data: PatientInput):
    # Hitung otomatis 3 fitur klinis sesuai tahap preprocessing Part 2
    high_glucose = 1 if data.glucose >= 126 else 0
    obese_bmi = 1 if data.bmi >= 30.0 else 0
    glucose_per_age = data.glucose / (data.age + 1)

    features = np.array([[
        data.pregnancies,
        data.glucose,
        data.blood_pressure,
        data.skin_thickness,
        data.insulin,
        data.bmi,
        data.pedigree,
        data.age,
        high_glucose,
        obese_bmi,
        glucose_per_age
    ]])

    features_scaled = scaler.transform(features)
    prediction = int(model.predict(features_scaled)[0])
    probability = float(model.predict_proba(features_scaled)[0][1] * 100)

    return {
        "prediction": prediction,
        "label": "Berisiko Diabetes" if prediction == 1 else "Normal / Tidak Berisiko",
        "probability": round(probability, 2),
        "clinical_flags": {
            "high_glucose": bool(high_glucose),
            "obese_bmi": bool(obese_bmi)
        }
    }