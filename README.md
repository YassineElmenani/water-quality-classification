# 💧 Water Quality Prediction System

## 📌 Project Overview

This project presents an intelligent system that predicts whether water is safe to drink based on several physicochemical parameters.

The system is built using **Machine Learning** and provides a simple interface for users to input water characteristics and receive a prediction in real time.

The core of the project is a trained **Random Forest model**, exposed through a **FastAPI backend**, and accessible via a **user-friendly frontend interface**.

---

## 🎯 Objectives

* Predict water potability (Safe / Not Safe)
* Build and train a Machine Learning model
* Develop an API to serve predictions
* Create a simple and interactive user interface
* Demonstrate an end-to-end pipeline

---

## 🧠 Machine Learning Model

* Algorithm: Random Forest Classifier
* Task: Binary Classification (Potable / Not Potable)

### Key Concepts:

* Multiple decision trees
* Voting mechanism for final prediction
* Handles complex relationships between parameters

### Preprocessing:

* Missing values handled using mean imputation
* Dataset balancing applied to avoid bias
* Train/Test split for evaluation

---

## 🏗️ System Architecture

The system is composed of three main components:

1. **Frontend**

   * Built with HTML, CSS, JavaScript
   * Allows user to input parameters

2. **Backend (API)**

   * Built with FastAPI
   * Handles requests and communicates with the model

3. **Machine Learning Model**

   * Receives input data
   * Returns prediction (Safe / Not Safe)

### 🔄 Workflow:

User → Frontend → API → Model → API → Frontend → Result

---

## 📊 Dataset

The dataset contains water quality parameters such as:

* pH
* Hardness
* Solids
* Chloramines
* Sulfate
* Conductivity
* Organic Carbon
* Trihalomethanes
* Turbidity

Target variable:

* **Potability** (1 = Safe, 0 = Not Safe)

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone (https://github.com/YassineElmenani/water-quality-classification.git)
cd water-quality-classification
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Run the Project

### 1. Train the model (optional)

```bash
python services/train_model.py
```

### 2. Run the API server

```bash
uvicorn api.main:app --reload
```

### 3. Open the application

Go to:

```
http://127.0.0.1:8000
```

---

## 🔌 API Usage

### Endpoint:

```
POST /predict
```

### Example JSON Input:

```json
{
  "ph": 7.2,
  "Hardness": 145.805402,
  "Solids": 13168.529156,
  "Chloramines": 9.444471,
  "Sulfate": 310.583374,
  "Conductivity": 592.659021,
  "Organic_carbon": 8.606397,
  "Trihalomethanes": 77.577460,
  "Turbidity": 3.875165
}
```

### Response:

```json
{
  "result": "Water is Safe"
}
```

---

## 🧪 Example Tests

### ✅ Safe Water Example

* Balanced parameters
* Prediction: Safe

### ❌ Not Safe Example

* High solids / contaminants
* Prediction: Not Safe

---

## 🧰 Technologies Used

* Python
* Pandas
* Scikit-learn
* FastAPI
* HTML / CSS / JavaScript

---

## 🔁 MLOps Practices

* Model saving using `joblib`
* Reproducible training pipeline
* Structured project organization

---

## 📈 Results

* Model accuracy: ~62%
* Performs reasonably well on unseen data
* Demonstrates real-world feasibility

---

## 🚧 Limitations

* Limited dataset quality
* Moderate accuracy
* No real sensor integration

---

## 🔮 Future Improvements

* Use larger and cleaner datasets
* Try advanced models (XGBoost, Neural Networks)
* Add real-time sensor data (IoT integration)
* Deploy system to cloud

---

## 👨‍💻 Authors

* Yassen El Menani
* Elmir Nassima
* Abderrahim Harrat

---

## 📚 Notes

This project was developed as part of a Master-level course in:
**Ingénierie Informatique et Systèmes Embarqués**

---

## ⚠️ Disclaimer

This system is for educational purposes only and should not be used for real-world health decisions without proper validation.
