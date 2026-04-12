from fastapi import FastAPI
from api.schemas.input import WaterInput
from api.services.predictor import predict_water

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API is working"}

@app.post("/predict")
def predict(data: WaterInput):
    result = predict_water(data)
    return {"result": result}