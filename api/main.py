from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from api.schemas.input import WaterInput
from api.services.predictor import predict_water

app = FastAPI()

app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/", response_class=HTMLResponse)
def get_ui():
    with open("frontend/index.html", "r", encoding="utf-8") as file:
        return file.read()

@app.post("/predict")
def predict(data: WaterInput):
    result = predict_water(data)
    return {"result": result}