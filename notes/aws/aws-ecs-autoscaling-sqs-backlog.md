---
title: Scaling ECS Fargate Workers on SQS Queue Backlog
category: aws
published: 2026-12-28
---
# Scaling ECS Fargate Workers on SQS Queue Backlog

Scale asynchronous ECS Fargate consumer services smoothly based on SQS message age and queue depth instead of relying solely on CPU utilization.

## AWS CLI Target Tracking Policy

```bash
aws application-autoscaling register-scalable-target \
  --service-namespace ecs \
  --scalable-dimension ecs:service:DesiredCount \
  --resource-id service/prod-cluster/worker-service \
  --min-capacity 1 \
  --max-capacity 20

aws application-autoscaling put-scaling-policy \
  --service-namespace ecs \
  --scalable-dimension ecs:service:DesiredCount \
  --resource-id service/prod-cluster/worker-service \
  --policy-name sqs-oldest-message-scaling \
  --policy-type TargetTrackingScaling \
  --target-tracking-scaling-policy-configuration '{
    "TargetValue": 60.0,
    "CustomizedMetricSpecification": {
      "MetricName": "ApproximateAgeOfOldestMessage",
      "Namespace": "AWS/SQS",
      "Dimensions": [{"Name": "QueueName", "Value": "prod-jobs-queue"}],
      "Statistic": "Maximum"
    },
    "ScaleInCooldown": 300,
    "ScaleOutCooldown": 60
  }'
```

## Best Practices
- Scale on `ApproximateAgeOfOldestMessage` rather than `ApproximateNumberOfMessagesVisible` when job processing times vary.
- Set a generous `ScaleInCooldown` (e.g., `300s`) and handle `SIGTERM` gracefully so in-flight SQS messages are not re-queued mid-job.
- Always configure a Dead-Letter Queue (`maxReceiveCount: 3-5`) to prevent poison-pill messages from pinning worker capacity at max.
