from fastapi import FastAPI, Query

from src.services import create_prediction

app = FastAPI(
    title="My Docker App",
    description="A sample FastAPI application for Hugging Face Docker Spaces.",
    version="1.0.0",
)


@app.get("/")
def home():
    return {
        "message": "Hello from Hugging Face Docker Space!",
        "docs": "/docs",
    }


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/predict")
def predict(value: float = Query(..., description="A numeric input value")):
    return create_prediction(value)
