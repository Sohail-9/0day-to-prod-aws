---
title: Reducing AWS Lambda Cold Starts with Graviton2 and Provisioned Concurrency
category: aws
published: 2026-12-13
---
# Reducing AWS Lambda Cold Starts with Graviton2 and Provisioned Concurrency

Cut p99 API latency and compute spend by running Lambda functions on `arm64` Graviton2 with targeted provisioned concurrency and lean deployment bundles.

## Terraform Pattern

```hcl
resource "aws_lambda_function" "checkout_api" {
  function_name = "prod-checkout-api"
  role          = aws_iam_role.lambda_exec.arn
  handler       = "index.handler"
  runtime       = "nodejs22.x"
  architectures = ["arm64"]
  memory_size   = 1024
  timeout       = 10
  filename      = "dist/checkout.zip"
}

resource "aws_lambda_provisioned_concurrency_config" "checkout_api" {
  function_name                     = aws_lambda_function.checkout_api.function_name
  qualifier                         = aws_lambda_alias.live.name
  provisioned_concurrent_executions = 5
}
```

## Optimization Checklist
- Keep VPC-attached Lambdas out of public subnets and reuse existing ENIs across subnets with matching security groups.
- Move SDK clients and DB connection initialization outside the handler so warm invocations reuse TCP/TLS connections.
- Use Application Auto Scaling on `lambda:function:ProvisionedConcurrency` to scale warm capacity during peak business hours only.

