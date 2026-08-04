from fastapi.testclient import TestClient
from src.gateway_observability.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_ingest_telemetry_endpoint():
    payload = {"spans": [{"trace_id": "tr-101"}]}
    response = client.post("/api/v1/telemetry/ingest", json=payload)
    assert response.status_code == 200
    assert response.json()["spans_processed"] >= 1

def test_token_metrics_endpoint():
    response = client.get("/api/v1/telemetry/metrics/tokens")
    assert response.status_code == 200
    assert response.json()["total_prompt_tokens"] > 0
