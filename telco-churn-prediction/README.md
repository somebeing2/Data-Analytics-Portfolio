# Telco Customer Churn Prediction

End-to-end predictive modeling project for customer churn in telecom. Focuses on clean feature engineering, rigorous model comparison, probability calibration, and an interactive scoring application that surfaces business value.

## Business Context

Churn is expensive. Identifying high-risk customers allows targeted retention offers. The project measures not only predictive power but also the lift of a retention campaign under realistic precision-recall trade-offs.

## Approach

- Data cleaning: TotalCharges coercion, tenure binning, service interaction flags.
- Feature engineering: tenure groups, monthly-to-total ratios, contract and payment method encodings, service count.
- Pipelines: scikit-learn ColumnTransformer with scaling and one-hot encoding.
- Models: XGBoost and LightGBM with early stopping and hyperparameter awareness.
- Evaluation: stratified hold-out, ROC-AUC, PR-AUC, calibration curves, threshold analysis for expected value of retention.
- Explainability: SHAP summary and dependence plots (optional local install).
- Application: Streamlit app for single-customer scoring and cohort simulation.

## Results (hold-out)

- XGBoost: ROC-AUC ≈ 0.835, PR-AUC ≈ 0.653
- LightGBM: ROC-AUC ≈ 0.833, PR-AUC ≈ 0.647
- Top decile lift typically 3–4× base rate on this dataset.

## Run

```bash
cd telco-churn-prediction
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

Place the public IBM Telco Customer Churn CSV as `data/telco_churn.csv`.

## Advanced Elements

Probability calibration, threshold optimization for business cost, feature importance stability, and modular pipeline design suitable for later deployment.
