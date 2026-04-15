import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.utils import resample

# =========================
# 1. Load dataset
# =========================
print("Loading dataset...")

df = pd.read_csv("data/water_potability.csv")

print("\nMissing values:")
print(df.isnull().sum())

# =========================
# 2. Clean missing values
# =========================
df.fillna(df.mean(), inplace=True)

# =========================
# 3. Balance dataset
# =========================
df_safe = df[df["Potability"] == 1]
df_not_safe = df[df["Potability"] == 0]

df_not_down = resample(
    df_not_safe,
    replace=False,
    n_samples=len(df_safe),
    random_state=42
)

df_balanced = pd.concat([df_safe, df_not_down])

print("\nBalanced dataset:")
print(df_balanced["Potability"].value_counts())

# =========================
# 4. Features & target
# =========================
X = df_balanced.drop("Potability", axis=1)
y = df_balanced["Potability"]

# =========================
# 5. Train / Test split
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# =========================
# 6. Train model
# =========================
model = RandomForestClassifier(
    n_estimators=200,
    random_state=42,
    class_weight="balanced"
)

model.fit(X_train, y_train)

# =========================
# 7. Evaluate model
# =========================
y_pred = model.predict(X_test)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# =========================
# 8. Save model
# =========================
os.makedirs("model", exist_ok=True)

joblib.dump(model, "model/model.pkl")

print("\nModel saved successfully ✔")

# =========================
# 9. Test sample
# =========================
sample = pd.DataFrame([{
    "ph": 7.2,
    "Hardness": 150,
    "Solids": 10000,
    "Chloramines": 6.5,
    "Sulfate": 250,
    "Conductivity": 350,
    "Organic_carbon": 8,
    "Trihalomethanes": 60,
    "Turbidity": 3
}])

prediction = model.predict(sample)

print("\nManual test prediction:", prediction)
# ناخدو واحد example potable
safe_sample = df[df["Potability"] == 1].iloc[0]

# ناخدو واحد example not potable
not_safe_sample = df[df["Potability"] == 0].iloc[0]

print("\nSAFE SAMPLE:")
print(safe_sample)

print("\nNOT SAFE SAMPLE:")
print(not_safe_sample)