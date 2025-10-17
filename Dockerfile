# syntax=docker/dockerfile:1
FROM python:3.12-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Install runtime deps
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy app source
COPY app ./app

# Non-root user (optional but recommended)
RUN useradd -m appuser
USER appuser

EXPOSE 8080
# Gunicorn binds to 0.0.0.0:8080 and serves Flask app
CMD ["gunicorn", "-w", "2", "-k", "gthread", "--threads", "4", "-b", "0.0.0.0:8080", "app.main:app"]
