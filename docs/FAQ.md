# Frequently Asked Questions (FAQ)

### Q1: What is gateway-observability?
`gateway-observability` is an enterprise telemetry collector, distributed tracing aggregator, and metric analytics platform for API and LLM gateways. It ingests OTLP trace spans, calculates latency distributions (p50/p90/p99), and exports metrics to Prometheus and CloudWatch.

### Q2: Is OpenTelemetry supported out of the box?
Yes, `gateway-observability` accepts standard OpenTelemetry (OTel) OTLP HTTP/gRPC span batches on port 4318 / 4317.

### Q3: How do I run the Pytest test suite?
Run `pytest -v tests/` in the root directory to execute all unit, integration, and API tests.
