---
title: Distributed Tracing on ECS Fargate with AWS Distro for OpenTelemetry
category: observability
published: 2026-12-15
---
# Distributed Tracing on ECS Fargate with AWS Distro for OpenTelemetry

Capture end-to-end request traces and custom metrics from ECS Fargate tasks without vendor lock-in by running the ADOT Collector as a task sidecar.

## ECS Task Definition Snippet

```json
{
  "name": "aws-otel-collector",
  "image": "public.ecr.aws/aws-observability/aws-otel-collector:latest",
  "essential": true,
  "command": ["--config=/etc/ecs/ecs-default-config.yaml"],
  "portMappings": [
    { "containerPort": 4317, "protocol": "tcp" },
    { "containerPort": 4318, "protocol": "tcp" }
  ],
  "logConfiguration": {
    "logDriver": "awslogs",
    "options": {
      "awslogs-group": "/ecs/prod-adot-collector",
      "awslogs-region": "us-east-1",
      "awslogs-stream-prefix": "adot"
    }
  }
}
```

## Best Practices
- Point application containers to `OTEL_EXPORTER_OTLP_ENDPOINT=http://localhost:4317` so telemetry stays on task loopback.
- Configure tail-based or head-based sampling (e.g., 5% baseline + 100% on `HTTP >= 500`) to keep X-Ray ingestion costs predictable.
- Grant the ECS task role `xray:PutTraceSegments` and `xray:PutTelemetryRecords` alongside `cloudwatch:PutMetricData`.

