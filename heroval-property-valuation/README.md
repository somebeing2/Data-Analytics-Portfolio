# HeroVal-AI: Digital Property Valuation and Underwriting Risk Engine

Advanced multi-modal Automated Valuation Model built for the Hero Housing Fintech Challenge. Combines hierarchical spatial modeling, inductive conformal prediction for guaranteed coverage, geospatial features, and a full underwriting decision engine.

## Business Context

Physical property appraisals in Indian retail housing finance are slow (3–7 days) and expensive. An accurate, auditable digital valuation with calibrated uncertainty enables straight-through processing for low-risk cases while flagging high-risk files for human review.

## Approach

- Synthetic multi-city transaction generator reflecting Indian micro-markets.
- Hierarchical spatial LightGBM with H3 hexagonal indexing and neighborhood comps.
- Satellite-derived features (NDVI, density, rooftop grade) and infrastructure metrics (road width, metro distance).
- Inductive conformal prediction for distribution-free 90% prediction intervals.
- Explainability via factor attribution (TreeSHAP-style waterfall in rupees).
- Tri-track underwriting engine (Green/Amber/Red) with LTV recommendations and TAT estimates.
- Dual interface: Streamlit application and FastAPI service.

## Key Results (hackathon evaluation)

- Median Absolute Percentage Error: 4.61%
- P10 precision: 83.3%
- Empirical 90% conformal coverage achieved
- Sub-100 ms inference

## Run

```bash
cd heroval-property-valuation
pip install -r requirements.txt
python train_model.py
streamlit run streamlit_app.py
```

This folder contains a complete, runnable structure. Execute training to regenerate model artifacts.

## Advanced Elements

Uncertainty quantification with conformal prediction, geospatial hierarchy, multi-modal feature fusion, business-rule underwriting layer, and dual serving interfaces.
