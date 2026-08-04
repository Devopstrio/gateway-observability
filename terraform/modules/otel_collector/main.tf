resource "aws_lb" "observability_alb" {
  name               = "gateway-observability-alb"
  internal           = false
  load_balancer_type = "application"
}
