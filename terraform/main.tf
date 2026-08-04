terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.50.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

module "network" {
  source      = "./modules/network"
  vpc_cidr    = var.vpc_cidr
  environment = var.environment
}

module "prometheus_metrics" {
  source          = "./modules/prometheus_metrics"
  workspace_alias = "gateway-observability-${var.environment}"
}

module "telemetry_alerts" {
  source     = "./modules/telemetry_alerts"
  alarm_name = "p99-latency-slo-${var.environment}"
}

module "otel_collector" {
  source   = "./modules/otel_collector"
  alb_name = "gateway-observability-alb-${var.environment}"
}
