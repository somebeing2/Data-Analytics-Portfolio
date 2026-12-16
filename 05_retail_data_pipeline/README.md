# Retail Data Pipeline

ETL pipeline that cleans raw sales data, builds a star schema, and runs data quality checks using Python and DuckDB.

## Problem

Turn raw operational data into reliable, analysis-ready tables with documented transformations and quality controls.

## Approach

- Extract raw data (or generate synthetic).
- Transform: clean dates, clip values, derive measures.
- Load star schema: fact_orders, dim_date, dim_product, dim_customer.
- Quality checks: row counts, nulls, uniqueness.

## Run

```bash
cd 05_retail_data_pipeline
pip install -r requirements.txt
python pipeline.py
```

Produces retail.db with queryable tables.

Full original repository: https://github.com/somebeing2/retail-data-pipeline
