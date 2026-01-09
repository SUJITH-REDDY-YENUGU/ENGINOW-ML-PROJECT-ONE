
---

## 📄 requirements.txt
```txt
pandas
numpy
scikit-learn
matplotlib
seaborn
joblib
```



## 📄 README.md
```markdown
# Customer Purchase Prediction Project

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
│   ├── 01_data_eda.ipynb   # Exploratory Data Analysis
│   ├── 02_preprocessing.ipynb # Cleaning + Feature Engineering
│   └── 03_modeling.ipynb   # Model training + evaluation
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
3. run main.py as they are saved here already.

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



FINALLY HERE MY END TO END FLOW CHANGING SOME FLOW ACCORDING TO MYSELF

data/raw → notebooks/01_data_eda.ipynb → notebooks/02_preprocessing.ipynb 
→ data/processed → notebooks/03_modeling.ipynb → models/ + results/ 
→ main.py (prediction)
