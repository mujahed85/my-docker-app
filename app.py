import os

try:
    import spaces
except ImportError:
    class _SpacesFallback:
        @staticmethod
        def GPU(fn=None, **_kwargs):
            if fn is None:
                return lambda f: f
            return fn

    spaces = _SpacesFallback()

import gradio as gr
from fastapi import FastAPI, Query

from src.services import create_prediction


def register_api_routes(target_app: FastAPI) -> None:
    """Attach REST health and prediction endpoints to a FastAPI app."""

    @target_app.get("/health")
    def health():
        return {"status": "healthy"}

    @target_app.get("/predict")
    def predict(value: float = Query(..., description="A numeric input value")):
        return create_prediction(value)


@spaces.GPU
def run_prediction(value: float) -> dict:
    """Gradio callback wired for ZeroGPU Spaces."""
    return create_prediction(value)


demo = gr.Interface(
    fn=run_prediction,
    inputs=gr.Number(value=10, label="Input value"),
    outputs=gr.JSON(label="Prediction result"),
    title="My FastAPI + Gradio App",
    description="Interactive UI backed by FastAPI (/health, /predict).",
)


def create_asgi_app() -> FastAPI:
    """Build the FastAPI ASGI app with Gradio mounted (used by uvicorn/Docker)."""
    fastapi_app = FastAPI(
        title="My Docker App",
        description="A sample FastAPI + Gradio application for Hugging Face Spaces.",
        version="1.0.0",
    )
    register_api_routes(fastapi_app)
    return gr.mount_gradio_app(fastapi_app, demo, path="/")


if __name__ != "__main__":
    app = create_asgi_app()
else:
    launch_kwargs = {
        "server_name": os.environ.get("GRADIO_SERVER_NAME", "0.0.0.0"),
        "prevent_thread_lock": True,
    }
    if "PORT" in os.environ:
        launch_kwargs["server_port"] = int(os.environ["PORT"])

    launched_app, _, _ = demo.launch(**launch_kwargs)
    register_api_routes(launched_app)
    demo.block_thread()
