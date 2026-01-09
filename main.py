import os
import joblib
import pandas as pd


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, "models", "randomforest.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "data", "processed", "scaler.pkl"))
encoders = joblib.load(os.path.join(BASE_DIR, "data", "processed", "label_encoder.pkl"))

def run_prediction():
    
    sample_data = {
        "Age": 29,
        "Gender": 1,              
        "AnnualIncome": 45000,
        "NumberOfPurchases": 5,
        "ProductCategory": 2,     
        "TimeSpentOnWebsite": 120,
        "LoyaltyProgram": 1,
        "DiscountsAvailed": 2,
        "IncomeCategory": "Medium",
        "AgeGroup": "Young Adult",
        "TimeSpent Category": "High"
    }

    df = pd.DataFrame([sample_data])

    
    for col, encoder in encoders.items():
        if col in df.columns:
            df[col] = encoder.transform(df[col].astype(str))

    
    scale_cols = scaler.feature_names_in_
    df[scale_cols] = scaler.transform(df[scale_cols])

    
    prediction = model.predict(df)[0]
    print("Prediction:", prediction)

if __name__ == "__main__":
    run_prediction()
