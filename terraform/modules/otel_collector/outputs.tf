output "alb_dns_name" {
  value       = aws_lb.observability_alb.dns_name
  description = "ALB DNS Endpoint Name"
}
