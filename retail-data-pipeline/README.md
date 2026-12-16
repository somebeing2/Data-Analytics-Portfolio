# Retail Data Pipeline

Production-oriented ETL pipeline that builds a clean star schema from raw sales data, with explicit data quality gates and dimensional modeling best practices.

## Business Context

Reliable downstream analytics and ML require a trusted data model. This pipeline demonstrates extract-transform-load discipline, slowly-changing dimension patterns (simplified), and auditability.

## Approach

- Extract: raw CSV or synthetic generator with realistic noise.
- Transform: date parsing, type enforcement, business rule application (negative quantity handling, date validity).
- Load: star schema in DuckDB
  - fact_orders (grain: order line)
  - dim_date, dim_product, dim_customer, dim_geography
- Quality checks: row count reconciliation, null rates, referential integrity, uniqueness, range checks.
- Logging: simple audit trail of load timestamps and check results.

## Run

```bash
cd retail-data-pipeline
pip install -r requirements.txt
python pipeline.py
```

Produces `retail.db` ready for BI or further modeling.

## Advanced Elements

Star schema design, data quality framework, surrogate keys, and patterns that scale to scheduled orchestration (Airflow/dbt style).
