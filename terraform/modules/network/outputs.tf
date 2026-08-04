output "vpc_id" {
  value       = aws_vpc.observability_vpc.id
  description = "Provisioned VPC ID"
}
