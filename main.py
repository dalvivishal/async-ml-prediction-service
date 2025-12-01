# main.py
import logging
import asyncio
import joblib
import pandas as pd
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from database import init_db, AsyncSessionLocal, PredictionLog

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

app = FastAPI()
model = None


@app.on_event("startup")
async def startup_event():
    global model
    await init_db()
    model = joblib.load("house_price_model.pkl")
    logger.info("Model loaded and DB initialized.")


class HouseFeatures(BaseModel):
    sqft: int
    bedrooms: int
    location: str


async def log_prediction(sqft: int, price: float):
    async with AsyncSessionLocal() as session:
        log_entry = PredictionLog(sqft=sqft, predicted_price=price)
        session.add(log_entry)
        await session.commit()
        logger.info(f"Logged prediction: {price} for {sqft} sqft")


@app.post("/predict")
async def predict_price(features: HouseFeatures, background_tasks: BackgroundTasks):
    try:
        input_df = pd.DataFrame([features.dict()])

        prediction = model.predict(input_df)[0]

        background_tasks.add_task(log_prediction, features.sqft, prediction)

        return {"predicted_price": round(prediction, 2)}

    except Exception as e:
        logger.error(f"Prediction error: {e}")
        return {"error": f"Prediction failed: {e}"}
