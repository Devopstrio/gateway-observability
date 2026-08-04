<div align="center">

<img src="https://raw.githubusercontent.com/Devopstrio/.github/main/assets/Browser_logo.png" height="90"/>

<h1>gateway-observability</h1>

<p><strong>Enterprise API Gateway Telemetry Collector, Tracing Aggregator & Metric Analytics Platform</strong></p>

[![Build Status](https://img.shields.io/badge/Build-Passing-10B981?style=flat-square)](https://devopstrio.co.uk)
[![Python Version](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg?style=flat-square)](https://python.org)
[![Gateway Observability](https://img.shields.io/badge/Gateway-Observability-8B5CF6?style=flat-square)](https://devopstrio.co.uk)
[![Terraform](https://img.shields.io/badge/IaC-OpenTofu_1.8.5-FF5733?style=flat-square)](https://opentofu.org)

</div>

---

## Executive Summary

The **gateway-observability** repository provides an enterprise API gateway telemetry collector, distributed tracing aggregator, and metric analytics platform. It ingests OpenTelemetry (OTel) traces and metrics emitted by API & LLM gateway proxies, aggregates real-time gateway latency distributions (p50/p90/p99), extracts token consumption rates per tenant, and exports metrics to AWS Managed Prometheus, Grafana, and CloudWatch.

## Business Problem

Distributed enterprise API and LLM gateway architectures face severe observability challenges:
- **Fragmented Gateway Metrics**: Heterogeneous proxies emit disparate metric formats, preventing unified SLA visibility.
- **Uncontrolled Provider Outages**: Inability to isolate whether latency spikes originate from internal network proxies or upstream LLM provider endpoints.
- **Opaque Token Spend**: Lack of tenant-level prompt and completion token usage tracking across gateway proxies.

## Business Value

- **Unified SLA & Latency Telemetry**: Real-time p50, p90, and p99 gateway latency tracking with breach alarms (<200ms SLO).
- **Tenant Token Auditing**: Granular tracking of prompt and completion tokens ingested per client ID.
- **Vendor-Neutral OTel Ingestion**: Native OpenTelemetry OTLP standard ingestion for zero-vendor-lockin.

## Architecture

![Architecture Diagram](images/architecture_drawio.png)

### High-Level Execution Sequence

```mermaid
graph TD
    GatewayNodes["LLM Gateway / Provider Router / Ingress"] --> OTelIngestor["OpenTelemetry Gateway Ingestor"]
    OTelIngestor --> SpanProcessor["Distributed Span Processor & Token Metadata"]
    OTelIngestor --> LatencyAggregator["Latency Distribution Aggregator"]
    LatencyAggregator --> Exporters["Prometheus Scrape Endpoint & Grafana Dashboards"]
```

## Core Components

- **OTel Ingestor (`src/gateway_observability/collector/otel_ingestor.py`)**: OpenTelemetry OTLP HTTP/gRPC span batch ingestion collector.
- **Latency Aggregator (`src/gateway_observability/metrics/latency_aggregator.py`)**: Rolling p50/p90/p99 latency distribution calculator.
- **Span Processor (`src/gateway_observability/tracing/span_processor.py`)**: Span attribute extractor for token counts and HTTP statuses.
- **Settings Configuration (`src/gateway_observability/config/settings.py`)**: Prometheus and OTel collector settings manager.
- **FastAPI Observability REST API (`src/gateway_observability/api/routes.py`)**: Endpoints for trace ingestion, latency metrics, token analytics, and alert states.

## Repository Structure

```
gateway-observability/
├── .github/                            # CI/CD workflows, issue & PR templates, CODEOWNERS
├── architecture/                       # Mermaid sequence flow diagrams
├── deployment/                         # Kubernetes manifests & Kustomize environment overlays
├── docs/                               # Enterprise HLD, LLD, SDD, ADRs, Runbook, DR, & Go-Live manuals
├── examples/                           # Real-world request/response JSON payloads
├── images/                             # High-resolution architecture & workflow diagrams
├── src/gateway_observability/          # Python Observability source (api, collector, config, metrics, tracing)
├── terraform/                          # Multi-cloud OpenTofu / Terraform IaC modules (network, otel_collector, prometheus_metrics, telemetry_alerts)
├── tests/                              # Unit, integration, and API test suites
├── Dockerfile                          # Container build specification
├── docker-compose.yml                  # Multi-container local orchestration
├── pyproject.toml                      # PEP 621 package configuration
└── README.md                           # Accelerator documentation manual
```

## Capabilities

- **OTEL Trace Ingestion**: High-throughput OpenTelemetry span ingestion with batch acknowledgment.
- **Gateway SLA Tracking**: Rolling p50/p90/p99 latency calculation with CloudWatch SLO alarms.
- **Prometheus & Grafana Export**: Standard `/metrics` Prometheus scrape endpoint and Grafana dashboard support.
- **Multi-Cloud IaC Automation**: OpenTofu and Terraform modules for AWS Managed Prometheus, ALB, CloudWatch alarms, and VPC.

## Technology Stack

- **Core Observability Engine**: Python 3.11+, FastAPI 0.110+, Pydantic v2
- **Infrastructure as Code**: OpenTofu 1.8.5 / Terraform 1.6+
- **Containerization**: Docker, Docker Compose, Kubernetes 1.28+
- **Quality Assurance**: Pytest 8.0+, GitHub Actions CI

## Implementation

```bash
# Clone repository
git clone https://github.com/Devopstrio/gateway-observability.git
cd gateway-observability

# Install in editable mode
pip install -e .[dev]

# Run automated unit and integration tests
pytest -v tests/
```

## Deployment

### OpenTofu / Terraform Provisioning

```bash
cd terraform
tofu init
tofu plan
tofu apply -auto-approve
```

### Kubernetes Kustomize Deployment

```bash
kubectl apply -k deployment/kubernetes/overlays/prod/
```

## API Reference

- `GET /health` &mdash; Returns gateway observability service health status and version.
- `POST /api/v1/telemetry/ingest` &mdash; Ingests OpenTelemetry (OTel) trace spans and metrics from gateway proxies.
- `GET /api/v1/telemetry/metrics/latency` &mdash; Returns gateway p50/p90/p99 latency distribution metrics.
- `GET /api/v1/telemetry/metrics/tokens` &mdash; Returns prompt and completion token consumption analytics by provider.
- `GET /api/v1/telemetry/alerts` &mdash; Returns active telemetry alerts and threshold breach state.

## Examples

- [`examples/trace-ingestion/`](examples/trace-ingestion/) &mdash; Trace ingestion payload
- [`examples/latency-metrics/`](examples/latency-metrics/) &mdash; Latency metrics payload
- [`examples/token-analytics/`](examples/token-analytics/) &mdash; Token analytics payload

## Security

Refer to [`SECURITY.md`](SECURITY.md) for reporting security vulnerabilities. Non-root user execution, TLS 1.3 transport encryption, and IRSA role authentication are strictly enforced across deployments.

## Observability

The platform exports CloudWatch metric alarms (`P99LatencyMs`) to alert engineering teams if gateway p99 latency breaches the 200ms SLO threshold.

## Scalability

Horizontal pod autoscaling (HPA) overlays scale telemetry ingestor pods dynamically based on incoming trace span volume.

## Multi-cloud Strategy

Infrastructure blueprints support AWS Managed Prometheus & ALB deployment with modular extensions for Azure Monitor and GCP Cloud Monitoring.

## Roadmap

See [`docs/Roadmap.md`](docs/Roadmap.md) for upcoming milestones including Jaeger/Tempo distributed tracing exporters and ML-based latency anomaly detection.

## Contribution

See [`CONTRIBUTING.md`](CONTRIBUTING.md) and [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) for community standards and contribution workflows.

---

<div align="center">
© 2026 Devopstrio — Engineering the Autonomous Enterprise.
</div>
