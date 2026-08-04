# Operational Runbook: gateway-observability

## Routine Maintenance & Service Monitoring

- **Service Health**: Verify `GET /health` returns HTTP 200 OK.
- **Log Inspection**: Review CloudWatch log group `/aws/gateway-observability/gateway-observability`.
- **Pod Restart**: Execute `kubectl rollout restart deployment/gateway-observability -n gateway-observability`.

## Alert Response

### Alert: `GatewayLatencySLOBreach`
1. Query `/api/v1/telemetry/metrics/latency` for p99 distribution spikes.
2. Cross-reference provider error rates to isolate upstream cloud provider outages.
