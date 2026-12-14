from contextlib import asynccontextmanager
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from app.schemas import HouseFeatures, PredictionResponse

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR.parent / "model" / "model.joblib"
model = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load the model once when the server starts, not on every request
    global model
    model = joblib.load(MODEL_PATH)
    yield


app = FastAPI(title="California House Price API", version="1.0.0", lifespan=lifespan)


@app.get("/", include_in_schema=False)
def index():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/health")
def health():
    return {"status": "ok", "model_loaded": model is not None}


@app.post("/predict", response_model=PredictionResponse)
def predict(f: HouseFeatures):
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    # Same column order the model was trained on
    row = [[f.med_inc, f.house_age, f.ave_rooms, f.ave_bedrms,
            f.population, f.ave_occup, f.latitude, f.longitude]]
    # The dataset's target is in units of $100,000
    price = float(model.predict(row)[0]) * 100_000
    return PredictionResponse(predicted_price=round(price, 2))
