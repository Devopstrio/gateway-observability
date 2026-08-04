output "workspace_arn" {
  value       = aws_prometheus_workspace.observability_amp.arn
  description = "AWS Managed Prometheus Workspace ARN"
}

output "prometheus_endpoint" {
  value       = aws_prometheus_workspace.observability_amp.prometheus_endpoint
  description = "Prometheus Scrape Endpoint"
}
