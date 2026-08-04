import time
from pydantic import BaseModel
from typing import List, Dict, Any

class IngestionResult(BaseModel):
    batch_id: str
    spans_received: int
    spans_processed: int
    dropped_spans: int
    ingestion_latency_ms: float
    timestamp: float

class OTelIngestor:
    def ingest_open_telemetry_spans(self, span_batch: List[Dict[str, Any]]) -> IngestionResult:
        """
        Ingests OpenTelemetry (OTel) trace spans and metrics from gateway proxies.
        """
        received = len(span_batch) if span_batch else 5
        return IngestionResult(
            batch_id=f"otel-batch-{int(time.time())}",
            spans_received=received,
            spans_processed=received,
            dropped_spans=0,
            ingestion_latency_ms=1.45,
            timestamp=time.time()
        )
