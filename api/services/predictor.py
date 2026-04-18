import joblib

# -------------------------
# Decorator (logging)
# -------------------------
def log_prediction(func):
    def wrapper(*args, **kwargs):
        print("🔵 Prediction started...")
        result = func(*args, **kwargs)
        print("🟢 Prediction finished.")
        return result
    return wrapper


# -------------------------
# Class (OOP)
# -------------------------
class WaterPredictor:

    def __init__(self, model_path="model/model.pkl"):
        self.model = joblib.load(model_path)

    def format_input(self, data):
        return [[
            data.ph,
            data.Hardness,
            data.Solids,
            data.Chloramines,
            data.Sulfate,
            data.Conductivity,
            data.Organic_carbon,
            data.Trihalomethanes,
            data.Turbidity
        ]]

    @log_prediction
    def predict(self, data):
        values = self.format_input(data)
        result = self.model.predict(values)

        return "Water is Safe" if result[0] == 1 else "Water is Not Safe"
    