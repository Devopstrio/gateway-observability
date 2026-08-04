# Troubleshooting Guide: gateway-observability

## Common Diagnostic Procedures

| Symptom | Probable Cause | Remediation Action |
| ------- | -------------- | ------------------ |
| `HTTP 500` on `/api/v1/telemetry/ingest` | OTLP payload parsing error | Validate JSON/gRPC OTLP span format. |
| Missing Prometheus metrics | Scraping port blocked by NetworkPolicy | Ensure port `9090` is open for Prometheus scraper. |
| High trace span drop rate | Memory buffer overflow | Increase Kubernetes container memory limits via Kustomize overlay. |
