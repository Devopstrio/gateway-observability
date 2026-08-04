terraform {
  required_version = ">= 1.6.0"
}

resource "aws_vpc" "observability_vpc" {
  cidr_block           = var.vpc_cidr
  enable_dns_hostnames = true
  enable_dns_support   = true

  tags = {
    Name        = "gateway-observability-vpc"
    Environment = var.environment
    ManagedBy   = "Devopstrio"
  }
}
