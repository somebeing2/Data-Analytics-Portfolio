# HeroVal-AI: Digital Property Valuation & Underwriting Risk Engine

Hackathon submission for the Hero Housing Fintech Challenge (Problem Statement 1: AI-Powered Digital Property Valuation Engine for India).

In Indian retail housing finance, collateral valuation is one of the slowest and most expensive bottlenecks. Physical field appraisals take 3 to 7 business days and cost 1,500 to 3,500 rupees per file.

HeroVal-AI is a multi-modal geospatial Automated Valuation Model that fuses registration deeds, municipal circle rates, satellite imagery features, OpenStreetMap road networks, and inductive conformal prediction for 90 percent confidence bounds.

## Key Results (hackathon synthetic dataset)

- Median Absolute Percentage Error: 4.61 percent (versus higher portal and circle-rate baselines)
- P10 precision (within 10 percent): 83.28 percent
- Inference latency under 100 milliseconds
- 90 percent conformal coverage

## Structure

- streamlit_app.py: main interactive application
- train_model.py: data generation, LightGBM training, conformal calibration
- app/: FastAPI backend and engine
- models/: calibration JSON and sample data (run train_model.py to regenerate the LightGBM binary)
- tests/: unit tests

## Run

```bash
cd heroval-property-valuation
pip install -r requirements.txt
python train_model.py          # generates model and calibration artifacts
streamlit run streamlit_app.py
```

Alternative: uvicorn app.main:app --reload

This is a complete working copy of the original heroval-engine repository, restructured for the portfolio.
