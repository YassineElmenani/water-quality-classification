import joblib

model = joblib.load("model/model.pkl")

def predict_water(data):
    values = [[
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

    result = model.predict(values)

    return "Water is Safe" if result[0] == 1 else "Water is Not Safe"