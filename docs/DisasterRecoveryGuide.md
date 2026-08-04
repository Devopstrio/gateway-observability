# Disaster Recovery (DR) & Failover Plan

## Recovery Point Objective (RPO) & Recovery Time Objective (RTO)

- **RPO**: < 5 seconds (telemetry ring-buffer backed by ElastiCache Redis replication).
- **RTO**: < 60 seconds (automated pod failover across AWS AZs).

## Region Failover Procedure

1. Route 53 DNS failover shifts inbound OTel telemetry traffic to secondary region ALB.
2. Secondary Kubernetes cluster automatically scales `gateway-observability` deployment replicas.
