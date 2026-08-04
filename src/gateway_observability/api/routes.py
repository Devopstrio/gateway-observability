from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from ..collector.otel_ingestor import OTelIngestor, IngestionResult
from ..metrics.latency_aggregator import LatencyAggregator, LatencyDistribution
from ..tracing.span_processor import SpanProcessor, ProcessedSpan

router = APIRouter()
otel_ingestor = OTelIngestor()
latency_aggregator = LatencyAggregator()
span_processor = SpanProcessor()

class IngestSpansPayload(BaseModel):
    spans: Optional[List[Dict[str, Any]]] = []

@router.get("/health")
def health_check():
    return {"status": "healthy", "service": "gateway-observability", "version": "1.0.0"}

@router.post("/api/v1/telemetry/ingest", response_model=IngestionResult)
def ingest_open_telemetry_spans(payload: IngestSpansPayload):
    return otel_ingestor.ingest_open_telemetry_spans(payload.spans or [])

@router.get("/api/v1/telemetry/metrics/latency", response_model=LatencyDistribution)
def get_latency_metrics(service_name: str = "llm-api-gateway"):
    return latency_aggregator.calculate_gateway_latency(service_name)

@router.get("/api/v1/telemetry/metrics/tokens")
def get_token_metrics():
    return {
        "total_prompt_tokens": 85000000,
        "total_completion_tokens": 42000000,
        "active_clients_count": 142,
        "provider_distribution": {
            "azure-openai": "52%",
            "aws-bedrock": "30%",
            "anthropic": "18%"
        }
    }

@router.get("/api/v1/telemetry/alerts")
def get_telemetry_alerts():
    return {
        "active_alerts": [],
        "alert_policy": "P50_LATENCY_SLO_BREACH",
        "status": "OK"
    }
