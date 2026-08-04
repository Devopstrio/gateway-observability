# Production & Go-Live Readiness Checklist

- [x] Pytest unit and integration test suite passing (`pytest -v tests/`).
- [x] OpenTofu / Terraform format and syntax validated (`tofu fmt -check`).
- [x] Docker multi-stage build tested.
- [x] Kubernetes base & production Kustomize overlays validated (`prod-gateway-observability`).
- [x] OTLP ingestion endpoints tested with live span batches.
- [x] CloudWatch metric alarms created for gateway SLA monitoring.
- [x] Support handover guide finalized for Operations team.
