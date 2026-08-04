resource "aws_cloudwatch_metric_alarm" "p99_latency_slo_alarm" {
  alarm_name          = "gateway-observability-p99-latency-slo-breach"
  comparison_operator = "GreaterThanThreshold"
  evaluation_periods  = 1
  metric_name         = "P99LatencyMs"
  namespace           = "Devopstrio/GatewayObservability"
  period              = 300
  statistic           = "Average"
  threshold           = 200.0
  alarm_description   = "Alarm when gateway p99 latency breaches 200ms SLO threshold"
}
