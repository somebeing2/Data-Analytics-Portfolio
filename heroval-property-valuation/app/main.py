from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import json
import os

app = FastAPI(title="HeroVal-AI")

@app.get("/api/v1/health")
def health():
    return {"status": "healthy", "service": "HeroVal-AI"}

@app.get("/", response_class=HTMLResponse)
def serve_ui():
    return "<h1>HeroVal-AI Dashboard</h1><p>Full FastAPI backend available. See original structure for complete endpoints.</p>"
