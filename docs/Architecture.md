# Enterprise Gateway Observability Architecture

This document specifies the technical architecture and component design of the `gateway-observability` platform.

![Architecture Diagram](../images/architecture_drawio.png)

## End-to-End Architectural Layers

```mermaid
graph TD
    GatewayNodes[LLM Gateway / Provider Router / Ingress] --> OTelIngestor[OpenTelemetry Gateway Ingestor]
    OTelIngestor --> SpanProcessor[Distributed Span Processor & Token Metadata]
    OTelIngestor --> LatencyAggregator[Latency Distribution Aggregator]
    LatencyAggregator --> Exporters[Prometheus Scrape Endpoint & Grafana Dashboards]
```

### 1. OpenTelemetry Gateway Ingestor
`OTelIngestor` receives OTLP HTTP/gRPC span batches emitted by API proxies, evaluating batch size and ingestion latency.

### 2. Distributed Span Processor
`SpanProcessor` parses HTTP status codes, provider routing targets, and prompt/completion token usage metadata.

### 3. Latency Distribution Aggregator
`LatencyAggregator` calculates rolling p50, p90, and p99 gateway latency distributions to ensure SLA compliance.
