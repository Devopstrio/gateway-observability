FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml ./
COPY src/ src/

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -e .

EXPOSE 8080 9090

CMD ["uvicorn", "src.gateway_observability.main:app", "--host", "0.0.0.0", "--port", "8080"]
