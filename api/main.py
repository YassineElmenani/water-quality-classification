from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from api.schemas.input import WaterInput
from api.services.predictor import WaterPredictor

predictor = WaterPredictor()

app = FastAPI()

# Serve frontend files
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# UI route
@app.get("/", response_class=HTMLResponse)
def get_ui():
    with open("frontend/index.html", "r", encoding="utf-8") as file:
        return file.read()

@app.post("/predict")
async def predict(data: WaterInput):
    result = predictor.predict(data)
    return {"result": result}