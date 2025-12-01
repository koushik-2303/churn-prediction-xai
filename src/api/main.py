from pathlib import Path
import json
from typing import Literal

import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

# Base paths
BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "models" / "churn_model.pkl"
FEATURE_COLS_PATH = BASE_DIR / "models" / "feature_cols.json"

# Load model + feature columns at startup
model = joblib.load(MODEL_PATH)
with FEATURE_COLS_PATH.open() as f:
    FEATURE_COLS = json.load(f)

# 👈 THIS is the variable uvicorn is looking for
app = FastAPI(
    title="Churn Prediction API",
    version="1.0.0",
    description="API for predicting customer churn probability.",
)


class CustomerFeatures(BaseModel):
    age: int
    is_senior_citizen: int
    tenure_months: int
    contract_type: Literal["Month-to-month", "One year", "Two year"]
    has_phone_service: int
    has_internet_service: int
    has_streaming: int
    has_tech_support: int
    monthly_charges: float
    total_charges: float
    num_support_tickets: int
    num_logins_last_month: int
    has_autopay: int


def preprocess_input(customer: CustomerFeatures) -> np.ndarray:
    """Convert incoming JSON to the same feature format used for training."""
    df = pd.DataFrame([customer.dict()])
    df_encoded = pd.get_dummies(df, columns=["contract_type"], drop_first=True)
    df_encoded = df_encoded.reindex(columns=FEATURE_COLS, fill_value=0)
    return df_encoded.values


@app.get("/")
def root():
    return {"message": "Churn Prediction API is running", "health": "ok"}


@app.post("/predict")
def predict_churn(customer: CustomerFeatures):
    """
    Predict churn probability for a single customer.
    """
    X = preprocess_input(customer)
    proba = float(model.predict_proba(X)[0, 1])
    label = int(proba >= 0.5)
    return {
        "churn_probability": proba,
        "churn_label": label,
        "threshold": 0.5,
    }
