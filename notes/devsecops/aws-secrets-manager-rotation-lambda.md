---
title: Zero-Downtime RDS Credential Rotation with AWS Secrets Manager
category: devsecops
published: 2026-12-10
---
# Zero-Downtime RDS Credential Rotation with AWS Secrets Manager

Eliminate static database passwords by enabling managed dual-user rotation in AWS Secrets Manager and teaching services to reload credentials on auth failure.

## Terraform Pattern

```hcl
resource "aws_secretsmanager_secret" "rds_app" {
  name                    = "prod/app/rds-credentials"
  recovery_window_in_days = 7
}

resource "aws_secretsmanager_secret_rotation" "rds_app" {
  secret_id           = aws_secretsmanager_secret.rds_app.id
  rotation_lambda_arn = aws_lambda_function.rds_rotator.arn

  rotation_rules {
    automatically_after_days = 30
  }
}
```

## Operational Checklist
- Use alternating users (`AWSCURRENT` and `AWSPREVIOUS`) so active connection pools stay valid during the rotation window.
- Configure application database pools to invalidate cached secrets and re-read from Secrets Manager on `FATAL: password authentication failed`.
- Restrict the Secrets Manager VPC endpoint policy so only application task roles can call `secretsmanager:GetSecretValue`.

