---
title: My FastAPI Gradio Application
emoji: 🚀
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 6.32.0
python_version: '3.12'
app_file: app.py
pinned: false
---

# My FastAPI Docker Application

A minimal FastAPI application prepared for deployment as a Hugging Face Docker Space.

## Project structure

```text
my-docker-app/
├── Dockerfile
├── README.md
├── requirements.txt
├── app.py
└── src/
    └── services.py
```

## Run locally with Python

1. Create and activate a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the API:

   ```bash
   uvicorn app:app --reload --host 0.0.0.0 --port 7860
   ```

4. Open `http://localhost:7860` or the interactive API docs at
   `http://localhost:7860/docs`.

## Build and run with Docker

```bash
docker build -t my-docker-app .
docker run --rm -p 7860:7860 my-docker-app
```

Open `http://localhost:7860`.

## API endpoints

- `GET /` — welcome message
- `GET /health` — health check
- `GET /predict?value=10` — example prediction

The `/predict` endpoint is a demonstration only; replace its logic with your own model or service.
