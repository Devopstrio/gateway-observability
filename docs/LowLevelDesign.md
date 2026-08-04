# Low Level Design (LLD): gateway-observability

## 1. Class & Module Architecture

### `OTelIngestor` (`src/gateway_observability/collector/otel_ingestor.py`)
- Receives OTLP span batches, parses span attributes, and calculates ingestion throughput.

### `LatencyAggregator` (`src/gateway_observability/metrics/latency_aggregator.py`)
- Computes rolling p50, p90, and p99 latency distributions across target gateway services.

### `SpanProcessor` (`src/gateway_observability/tracing/span_processor.py`)
- Extracts HTTP status codes, prompt/completion token metadata, and provider routing tags.

## 2. API Data Contracts

- `POST /api/v1/telemetry/ingest` -> `IngestionResult`
- `GET /api/v1/telemetry/metrics/latency` -> `LatencyDistribution`
- `GET /api/v1/telemetry/metrics/tokens` -> Token telemetry metrics dictionary
- `GET /api/v1/telemetry/alerts` -> Telemetry alert state dictionary
