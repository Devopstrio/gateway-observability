# High Level Design (HLD): gateway-observability

## 1. Executive Overview

`gateway-observability` is an enterprise telemetry collector, distributed tracing aggregator, and metric analytics platform. It ingests OpenTelemetry (OTel) traces and metrics emitted by API & LLM gateway proxies, aggregates p50/p90/p99 latency distributions, tracks token usage rates by client and provider, and exports analytics to AWS Managed Prometheus and CloudWatch.

![Architecture Diagram](../images/architecture_drawio.png)

## 2. Core Functional Requirements

- **OTel Trace Ingestion**: High-throughput ingestion of OTLP gRPC/HTTP span batches.
- **Latency Distribution Analytics**: Calculation of p50, p90, and p99 gateway latencies.
- **Token Telemetry Extraction**: Real-time extraction of prompt and completion token counts per client ID.
- **Prometheus & Grafana Export**: Standard `/metrics` Prometheus scrape endpoint and Grafana dashboards.
