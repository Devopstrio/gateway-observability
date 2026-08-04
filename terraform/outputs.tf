output "vpc_id" {
  value       = module.network.vpc_id
  description = "VPC ID"
}

output "prometheus_endpoint" {
  value       = module.prometheus_metrics.prometheus_endpoint
  description = "AWS Managed Prometheus Endpoint"
}

output "alb_dns_name" {
  value       = module.otel_collector.alb_dns_name
  description = "Observability Ingestion ALB DNS Name"
}
