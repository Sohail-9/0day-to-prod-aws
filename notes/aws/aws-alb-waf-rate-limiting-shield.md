---
title: AWS WAFv2 and ALB Rate-Based Rules for API Protection
category: aws
published: 2026-12-07
---
# AWS WAFv2 and ALB Rate-Based Rules for API Protection

Shield public Application Load Balancers from credential stuffing and burst traffic by attaching AWS WAFv2 rate-based rules with managed IP reputation lists.

## Terraform Pattern

```hcl
resource "aws_wafv2_web_acl" "alb_api" {
  name  = "prod-alb-api-acl"
  scope = "REGIONAL"

  default_action {
    allow {}
  }

  rule {
    name     = "rate-limit-per-ip"
    priority = 10

    action {
      block {}
    }

    statement {
      rate_based_statement {
        limit              = 2000
        aggregate_key_type = "IP"
      }
    }

    visibility_config {
      cloudwatch_metrics_enabled = true
      metric_name                = "ProdAlbRateLimit"
      sampled_requests_enabled   = true
    }
  }

  visibility_config {
    cloudwatch_metrics_enabled = true
    metric_name                = "ProdAlbWebAcl"
    sampled_requests_enabled   = true
  }
}
```

## Operational Checklist
- Start new rate-based rules in `count` mode for 48 hours to baseline legitimate NAT gateway bursts.
- Exclude trusted partner webhooks or health-check paths with a `not_statement` before switching to `block`.
- Stream WAF logs to S3 or CloudWatch Logs with a 30-day retention policy for incident forensics.

