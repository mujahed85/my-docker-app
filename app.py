import os

import gradio as gr
import uvicorn
from fastapi import FastAPI, Query

from src.services import create_prediction

fastapi_app = FastAPI(
    title="My Docker App",
    description="A sample FastAPI + Gradio application for Hugging Face Spaces.",
    version="1.0.0",
)


@fastapi_app.get("/health")
def health():
    return {"status": "healthy"}


@fastapi_app.get("/predict")
def predict(value: float = Query(..., description="A numeric input value")):
    return create_prediction(value)


def run_prediction(value: float) -> dict:
    return create_prediction(value)


demo = gr.Interface(
    fn=run_prediction,
    inputs=gr.Number(value=10, label="Input value"),
    outputs=gr.JSON(label="Prediction result"),
    title="My FastAPI + Gradio App",
    description="Interactive UI backed by FastAPI (/health, /predict, /docs).",
)

app = gr.mount_gradio_app(fastapi_app, demo, path="/")


if __name__ == "__main__":
    port = int(os.environ.get("PORT", os.environ.get("GRADIO_SERVER_PORT", "7860")))
    uvicorn.run(app, host="0.0.0.0", port=port)
