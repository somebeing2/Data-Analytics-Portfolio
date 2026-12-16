# Telco Customer Churn Prediction

End-to-end predictive modeling for telecom customer churn. Demonstrates cleaning, feature engineering, model training, evaluation, and interactive scoring.

## Problem

Predict which customers are likely to churn so retention campaigns can be targeted effectively.

## Approach

- Clean TotalCharges and prepare features.
- scikit-learn pipeline with scaling and one-hot encoding.
- Train XGBoost and LightGBM.
- Evaluate with ROC-AUC and PR-AUC on stratified hold-out.
- Streamlit app for probability scoring.

## Results

Hold-out performance:
- XGBoost ROC-AUC 0.8346, PR-AUC 0.6525
- LightGBM ROC-AUC 0.8325, PR-AUC 0.6470

## Run

```bash
cd 03_telco_churn_prediction
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

Place the IBM Telco CSV in data/telco_churn.csv (public dataset).

Full original repository: https://github.com/somebeing2/telco-churn-prediction
