# ---- Build stage ----
FROM python:3.12-slim AS builder

WORKDIR /app
COPY app/requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# ---- Runtime stage ----
FROM python:3.12-slim

# Create non-root user (OpenShift requires this)
RUN useradd -m -u 1001 appuser

WORKDIR /app

COPY --from=builder /install /usr/local
COPY app/ .
COPY frontend/ ./frontend/

USER 1001

EXPOSE 5000

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "2", "--timeout", "60", "main:app"]
