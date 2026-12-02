---
title: ECS Fargate Deployment Circuit Breaker and Rollback
category: aws
published: 2026-12-02
---
# ECS Fargate Deployment Circuit Breaker and Rollback

Prevent broken container releases from stalling ECS/Fargate services by enabling the native deployment circuit breaker.

## Terraform Service Snippet

```hcl
resource "aws_ecs_service" "api" {
  name            = "api-service"
  cluster         = aws_ecs_cluster.main.id
  task_definition = aws_ecs_task_definition.api.arn
  desired_count   = 3
  launch_type     = "FARGATE"

  deployment_minimum_healthy_percent = 100
  deployment_maximum_percent         = 200

  deployment_circuit_breaker {
    enable   = true
    rollback = true
  }

  health_check_grace_period_seconds = 60
}
```

## Operational Notes
- Set `deployment_minimum_healthy_percent = 100` so old tasks stay healthy until new tasks pass ALB target group health checks.
- Combine with `ECS Deployment State Change` EventBridge rules to alert Slack/PagerDuty on automatic rollbacks.

