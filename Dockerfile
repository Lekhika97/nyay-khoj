# Nyay Khoj — web app (FastAPI + static frontend). Deployed on Render (render.yaml) after CI passes;
# also works on Google Cloud Run, Koyeb, Fly.io, Hugging Face Spaces (Docker) or any container host. Set PARAM_API_KEY as a secret for live search;
# without it the app runs in offline mode (prepared searches + "Find similar").
FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PORT=7860
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY data/index ./data/index

# Run as a non-root user; make the cache/log folder writable
RUN useradd -m -u 1000 user && chown -R user /app
USER user

EXPOSE 7860
CMD ["sh", "-c", "uvicorn src.api:app --host 0.0.0.0 --port ${PORT:-7860}"]
