
# 🛒 Customer Purchase Prediction Project

## 📌 Overview
This project predicts whether a customer will make a purchase based on demographic, behavioral, and engagement features.  
It uses **machine learning models** (Logistic Regression, Decision Tree, Random Forest, KNN) trained on a processed dataset with engineered features like income categories, age groups, and time spent categories.

---

## 📂 Project Structure
```
project/
│
├── data/
│   ├── raw/                # Original dataset
│   └── processed/          # Cleaned + engineered dataset, scalers, encoders
│
├── notebooks/
│   ├── 01_data_eda.ipynb       # Exploratory Data Analysis
│   ├── 02_preprocessing.ipynb  # Cleaning + Feature Engineering
│   └── 03_modeling.ipynb       # Model training + evaluation
│
├── models/                 # Saved trained models (.pkl)
├── results/                # Metrics and evaluation reports
├── main.py                 # Script to run predictions
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup
1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run `main.py` to load the saved models and generate predictions.

---

## 🚀 Usage
### Step 1: Run notebooks
- `01_data_eda.ipynb` → Explore dataset.  
- `02_preprocessing.ipynb` → Clean, impute, encode, scale, and engineer features. Saves processed dataset + preprocessing objects.  
- `03_modeling.ipynb` → Train models, evaluate, and save them into `models/`.

### Step 2: Run prediction script
```bash
python main.py
```
This loads:
- The trained model (`models/randomforest.pkl`)  
- The saved scaler (`data/processed/scaler.pkl`)  
- The saved encoders (`data/processed/label_encoder.pkl`)  

It applies preprocessing to new input data and prints the prediction.

---

## 📊 Insights
- Higher income and spending scores increase purchase likelihood.  
- Young adults and middle-aged customers are more likely to purchase.  
- Random Forest achieved the best accuracy among tested models.  

---

## 🔗 End-to-End Flow
```
data/raw → notebooks/01_data_eda.ipynb → notebooks/02_preprocessing.ipynb 
→ data/processed → notebooks/03_modeling.ipynb → models/ + results/ 
→ main.py (prediction)
```

---

## 🌐 Deployment

### ⚡ FastAPI Backend (Hugging Face Spaces)
The trained model is served via a FastAPI backend deployed on Hugging Face Spaces.  
- **API Endpoint:**  
  `https://Sujith2121-fastapi-enginow-ml-project-one-serving.hf.space/predict` [(sujith2121-fastapi-enginow-ml-project-one-serving.hf.space in Bing)](https://www.bing.com/search?q="https%3A%2F%2Fsujith2121-fastapi-enginow-ml-project-one-serving.hf.space%2Fpredict")  

You can send a request using `curl` or any HTTP client:
```bash
curl -X POST "https://Sujith2121-fastapi-enginow-ml-project-one-serving.hf.space/predict" \
     -H "Content-Type: application/json" \
     -d '{"Age":25,"Gender":1,"AnnualIncome":30000,"NumberOfPurchases":2,"ProductCategory":0,"TimeSpentOnWebsite":60,"LoyaltyProgram":1,"DiscountsAvailed":0,"IncomeCategory":"Medium","AgeGroup":"Young Adult","TimeSpent Category":"High"}'
```

---

### 🎨 Streamlit Frontend (Streamlit Cloud)
A user-friendly frontend is deployed on Streamlit Cloud to interact with the backend API.  
- **App URL:**  
  [https://enginow-app-project-one.streamlit.app/](https://enginow-app-project-one.streamlit.app/)  

Users can input customer details through the Streamlit UI, and predictions are fetched from the FastAPI backend in real time.

---

## ✅ Requirements
```txt
pandas
numpy
scikit-learn
matplotlib
seaborn
joblib
```

---
```
