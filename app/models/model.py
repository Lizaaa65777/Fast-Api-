import joblib
import os

MODEL_PATH = os.getenv("MODEL_PATH", "ml_models/svd_model.pkl")

def load_model():
    model = joblib.load(MODEL_PATH)
    return model

model = load_model()
