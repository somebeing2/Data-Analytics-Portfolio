# HeroVal Property Valuation and Underwriting Risk Engine

Hackathon project for Hero Housing Fintech Challenge: multi-modal Automated Valuation Model for Indian retail housing finance. Combines geospatial features, LightGBM, and inductive conformal prediction for statistically guaranteed intervals.

## Key Results (hackathon synthetic data)

- Median Absolute Percentage Error reduced to 4.61% (versus 14%+ portal baseline).
- 90% conformal prediction coverage.
- Sub-100ms inference.
- Projected ability to waive physical valuations on a large share of cases.

## Approach Highlights

- Hierarchical spatial LightGBM.
- Satellite-derived features (NDVI, built-up density).
- Conformal prediction for distribution-free intervals.
- Tri-track decision engine (green/amber/red) for underwriting.
- Full test suite and Streamlit + FastAPI interfaces.

## Run

See the original detailed repository for complete code, models, tests, and deployment instructions:

https://github.com/somebeing2/heroval-engine

This folder serves as the portfolio entry point. Clone the original for full execution.
