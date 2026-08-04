# Architecture Decision Records (ADRs)

## ADR-001: OpenTelemetry (OTel) Standard Protocol Adherence

- **Status**: Approved
- **Context**: Heterogeneous gateway proxies require a vendor-neutral telemetry ingestion protocol.
- **Decision**: Standardize on OTLP HTTP/gRPC span formats for all trace and metric ingestion.
- **Consequences**: Enables zero-code integration with standard OTel SDKs and proxy plugins.

## ADR-002: Prometheus Scraping & Exporting Model

- **Status**: Approved
- **Context**: Real-time metrics must be scrapable by AWS Managed Prometheus.
- **Decision**: Expose standard `/metrics` endpoint alongside REST APIs.
- **Consequences**: Native integration with AMP and Grafana visualization stack.
