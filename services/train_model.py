import pandas as pd
import os
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# 1. Debug (اختياري باش تتأكد من الاسم)
print("Files in data folder:", os.listdir("data"))

# 2. Load dataset (بالاسم الصحيح)
df = pd.read_csv("data/water_potability.csv")

# 3. Show basic info
print("\nFirst rows:")
print(df.head())

print("\nInfo:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())

# 4. Cleaning (important)
df.fillna(df.mean(), inplace=True)

# 5. Features & target
X = df.drop("Potability", axis=1)
y = df["Potability"]

# 6. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 7. Train model
model = RandomForestClassifier()
model.fit(X_train, y_train)

# 8. Evaluate
accuracy = model.score(X_test, y_test)
print("\nAccuracy:", accuracy)

# 9. Ensure model folder exists
os.makedirs("model", exist_ok=True)

# 10. Save model
joblib.dump(model, "model/model.pkl")
print("Model saved in model/model.pkl")

# 11. Test prediction


sample = pd.DataFrame([{
    "ph": 7.0,
    "Hardness": 100,
    "Solids": 5000,
    "Chloramines": 5,
    "Sulfate": 200,
    "Conductivity": 300,
    "Organic_carbon": 5,
    "Trihalomethanes": 40,
    "Turbidity": 2
}])

prediction = model.predict(sample)
print("Manual test prediction:", prediction)