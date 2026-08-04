# Security Hardening Guide

## Security Standards & Policies

1. **Non-Root Container Execution**: Dockerfile uses non-root user `appuser` (UID 10001).
2. **TLS 1.3 Transport Encryption**: Ingress ALB enforces TLS 1.3 HTTPS transport encryption for OTLP ingestion.
3. **IAM Least Privilege**: AWS Managed Prometheus access is authenticated via IAM Service Account (IRSA).
4. **Data Sanitization**: PII and sensitive token values are scrubbed before span persistence.
