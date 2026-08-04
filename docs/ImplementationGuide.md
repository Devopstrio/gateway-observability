# Enterprise Gateway Observability Implementation Guide

This guide details how to integrate and use the `gateway-observability` Python SDK.

## 1. Ingest OpenTelemetry Span Batches

```python
from gateway_observability import OTelIngestor

ingestor = OTelIngestor()
batch = [{"trace_id": "tr-001", "span_id": "sp-001", "duration_ms": 42.5}]
res = ingestor.ingest_open_telemetry_spans(batch)
print(f"Batch ID: {res.batch_id} | Spans Processed: {res.spans_processed} | Latency: {res.ingestion_latency_ms}ms")
```

## 2. Calculate Gateway Latency Distributions

```python
from gateway_observability import LatencyAggregator

aggregator = LatencyAggregator()
dist = aggregator.calculate_gateway_latency("llm-api-gateway")
print(f"Service: {dist.service_name} | p50: {dist.p50_latency_ms}ms | p99: {dist.p99_latency_ms}ms")
```

## 3. Process Trace Span Attributes

```python
from gateway_observability import SpanProcessor

processor = SpanProcessor()
span = processor.process_trace_span("tr-8849", "sp-109")
print(f"Trace: {span.trace_id} | Provider: {span.provider} | Tokens: {span.prompt_tokens + span.completion_tokens}")
```
