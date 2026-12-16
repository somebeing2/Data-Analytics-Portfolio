# HeroVal-AI: Digital Property Valuation and Underwriting Risk Engine

Complete portfolio copy of the Hero Housing Fintech Challenge submission.

This folder contains the full source structure. Run `python train_model.py` to generate the LightGBM model binary and conformal calibration artifacts (the large .pkl is not stored in Git).

## Quick Start

```bash
cd heroval-property-valuation
pip install -r requirements.txt
python train_model.py
streamlit run streamlit_app.py
```

No external repository is required. All code needed to train and serve the valuation engine is here.

## Key Capabilities

- Synthetic multi-city Indian property data generation
- Hierarchical spatial LightGBM
- Inductive conformal prediction (90% coverage)
- Geospatial (H3) and satellite-style features
- Underwriting decision engine (Green / Amber / Red channels)
- Streamlit interactive app and FastAPI service

See the original detailed documentation in the README for performance numbers and architecture.
