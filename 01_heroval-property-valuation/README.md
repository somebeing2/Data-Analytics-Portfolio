# 01 — HeroVal-AI: Digital Property Valuation and Underwriting Risk Engine

Complete self-contained portfolio project from the Hero Housing Fintech Challenge.

## Quick Start

```bash
cd 01_heroval-property-valuation
pip install -r requirements.txt
python train_model.py
streamlit run streamlit_app.py
```

Run `train_model.py` to generate the LightGBM model and conformal calibration artifacts. All code required to train and serve the engine is in this folder.

## Capabilities

Hierarchical spatial LightGBM, inductive conformal prediction (90% coverage), geospatial H3 features, satellite-style indices, underwriting decision engine (Green/Amber/Red), Streamlit app, and FastAPI service.
