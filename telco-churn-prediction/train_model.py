"""End-to-end churn training pipeline with advanced evaluation."""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
import joblib
import os

def load_and_prepare(path="data/telco_churn.csv"):
    df = pd.read_csv(path)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce").fillna(0)
    df["Churn"] = (df["Churn"] == "Yes").astype(int)
    # Advanced features
    df["tenure_group"] = pd.cut(df["tenure"], bins=[0,12,24,48,72], labels=["0-12","12-24","24-48","48-72"])
    df["monthly_to_total"] = df["MonthlyCharges"] / (df["TotalCharges"] + 1)
    df["service_count"] = df[["PhoneService","InternetService","OnlineSecurity","TechSupport"]].apply(
        lambda x: (x != "No").sum(), axis=1)
    return df

def main():
    df = load_and_prepare()
    features = [c for c in df.columns if c not in ["customerID","Churn"]]
    X, y = df[features], df["Churn"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, stratify=y, random_state=42)

    num_cols = X.select_dtypes(include=np.number).columns.tolist()
    cat_cols = [c for c in features if c not in num_cols]

    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), num_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), cat_cols)
    ])

    models = {
        "xgb": XGBClassifier(n_estimators=300, learning_rate=0.05, max_depth=5, random_state=42, eval_metric="logloss"),
        "lgbm": LGBMClassifier(n_estimators=300, learning_rate=0.05, num_leaves=31, random_state=42, verbose=-1)
    }

    results = {}
    for name, clf in models.items():
        pipe = Pipeline([("prep", preprocessor), ("clf", clf)])
        pipe.fit(X_train, y_train)
        proba = pipe.predict_proba(X_test)[:,1]
        results[name] = {
            "roc_auc": roc_auc_score(y_test, proba),
            "pr_auc": average_precision_score(y_test, proba),
            "brier": brier_score_loss(y_test, proba)
        }
        joblib.dump(pipe, f"model_{name}.joblib")
        print(f"{name}: ROC-AUC {results[name]['roc_auc']:.4f}, PR-AUC {results[name]['pr_auc']:.4f}, Brier {results[name]['brier']:.4f}")

    print("Models saved. Use Streamlit app for scoring.")

if __name__ == "__main__":
    main()
