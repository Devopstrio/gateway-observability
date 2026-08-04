from src.gateway_observability.collector.otel_ingestor import OTelIngestor

def test_ingest_open_telemetry_spans():
    ingestor = OTelIngestor()
    res = ingestor.ingest_open_telemetry_spans([{"trace_id": "tr-100", "span_id": "sp-100"}])

    assert res.spans_received == 1
    assert res.spans_processed == 1
    assert res.dropped_spans == 0
