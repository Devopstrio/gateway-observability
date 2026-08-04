# Changelog

All notable changes to the **gateway-observability** platform are documented in this file.

## [1.0.0] - 2026-08-04

### Added
- OpenTelemetry (OTel) Span Ingestor (`src/gateway_observability/collector/otel_ingestor.py`).
- Gateway Latency Aggregator (`src/gateway_observability/metrics/latency_aggregator.py`).
- Trace Span Attribute Processor (`src/gateway_observability/tracing/span_processor.py`).
- Modular OpenTofu / Terraform IaC blueprints (`terraform/modules/otel_collector`, `prometheus_metrics`, `telemetry_alerts`, `network`).
- Kubernetes Kustomize base and environment overlays (`deployment/kubernetes/`).
- Comprehensive Pytest test suite (`tests/`).
- Complete enterprise documentation suite (`docs/`).
