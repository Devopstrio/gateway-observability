# Repository Structure Guide

This guide explains the directory layout and module responsibilities.

```
gateway-observability/
├── .github/                            # CI/CD workflows, issue & PR templates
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
