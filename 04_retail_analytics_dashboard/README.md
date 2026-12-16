# Retail Analytics Dashboard

Interactive business intelligence dashboard for retail sales. Tracks KPIs, applies filters, shows trends, and surfaces recommendations.

## Problem

Provide clear visibility into sales, profit, and regional/category performance for operational decisions.

## Approach

- Load sales data and compute core metrics.
- Interactive filters (date, region, category).
- Plotly charts for trends and breakdowns.
- DuckDB for SQL-style aggregations.
- Summary recommendations.

## Run

```bash
cd 04_retail_analytics_dashboard
pip install -r requirements.txt
streamlit run app.py
```

Works with Superstore-style CSV in data/ or falls back to synthetic sample.

Full original repository: https://github.com/somebeing2/retail-analytics-dashboard
