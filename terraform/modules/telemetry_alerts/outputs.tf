output "alarm_arn" {
  value       = aws_cloudwatch_metric_alarm.p99_latency_slo_alarm.arn
  description = "CloudWatch Alarm ARN"
}
