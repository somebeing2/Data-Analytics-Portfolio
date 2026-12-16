# Retail Analytics Dashboard

Advanced interactive BI dashboard for retail sales. Goes beyond basic charts to include cohort-style views, contribution analysis, and recommendation logic driven by SQL aggregations.

## Business Context

Operations and commercial teams need fast answers on sales, margin, regional performance, and emerging trends. The dashboard supports drill-down and surfaces concrete next actions.

## Approach

- Data layer: DuckDB for fast SQL aggregations on sales facts.
- Metrics: revenue, profit, margin %, AOV, units, YoY/MoM growth, concentration (Pareto).
- Visuals: Plotly interactive time series, waterfall-style contribution, heatmaps, and ranked tables.
- Filters: date range, region, category, segment with cascading logic.
- Advanced analytics: top-decile customer/product contribution, seasonality indices, and automated insight generation.
- Recommendations: rule-based alerts for underperforming regions or high-growth categories.

## Run

```bash
cd retail-analytics-dashboard
pip install -r requirements.txt
streamlit run app.py
```

Supports Superstore-style CSV or generates a realistic synthetic sample.

## Advanced Elements

DuckDB window functions, contribution and Pareto analysis, automated narrative insights, and modular metric calculation suitable for later Power BI or production reporting.
