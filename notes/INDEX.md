# Cloud & DevOps Engineering Notes

Curated production runbooks, IaC patterns, and DevSecOps checklists.

| Published | Category | Note |
| :--- | :--- | :--- |
| 2026-12-31 | `aws` | [Private S3 Static Hosting Behind CloudFront OAC](aws/aws-s3-cloudfront-oac-static-hosting.md) |
| 2026-12-30 | `devsecops` | [Hardening GitHub Actions Workflows with SHA Pinning](devsecops/github-actions-supply-chain-pinning.md) |
| 2026-12-29 | `observability` | [Routing High-Severity AWS GuardDuty Findings via EventBridge](observability/aws-guardduty-eventbridge-slack-alerts.md) |
| 2026-12-28 | `aws` | [Scaling ECS Fargate Workers on SQS Queue Backlog](aws/aws-ecs-autoscaling-sqs-backlog.md) |
| 2026-12-27 | `devsecops` | [Auditing IAM Privilege Escalation with AWS CloudTrail Lake](devsecops/aws-cloudtrail-lake-security-audit.md) |
| 2026-12-26 | `kubernetes` | [Safe EKS Node Group Upgrades with PodDisruptionBudgets](kubernetes/eks-pod-disruption-budgets-upgrades.md) |
| 2026-12-25 | `devsecops` | [Envelope Encryption with AWS KMS Customer Managed Keys](devsecops/aws-kms-cmk-envelope-encryption.md) |
| 2026-12-24 | `aws` | [Keyless CloudFormation Deployments with GitHub Actions OIDC](aws/cloudformation-oidc-stack-deploy.md) |
| 2026-12-15 | `observability` | [Distributed Tracing on ECS Fargate with AWS Distro for OpenTelemetry](observability/opentelemetry-ecs-xray-tracing.md) |
| 2026-12-13 | `aws` | [Reducing AWS Lambda Cold Starts with Graviton2 and Provisioned Concurrency](aws/aws-lambda-cold-start-snapstart-arm64.md) |
| 2026-12-11 | `kubernetes` | [Migrating EKS Workloads from IRSA to EKS Pod Identity](kubernetes/eks-irsa-pod-identity-least-privilege.md) |
| 2026-12-11 | `aws` | [VPC Flow Logs Triage with Amazon Athena Partition Projection](aws/aws-vpc-flow-logs-athena-triage.md) |
| 2026-12-10 | `devsecops` | [Zero-Downtime RDS Credential Rotation with AWS Secrets Manager](devsecops/aws-secrets-manager-rotation-lambda.md) |
| 2026-12-09 | `terraform` | [Scheduled Terraform Drift Detection in GitHub Actions](terraform/terraform-drift-detection-ci.md) |
| 2026-12-08 | `kubernetes` | [EKS Karpenter NodePool Consolidation and Spot Fallback](kubernetes/eks-karpenter-node-consolidation.md) |
| 2026-12-07 | `aws` | [AWS WAFv2 and ALB Rate-Based Rules for API Protection](aws/aws-alb-waf-rate-limiting-shield.md) |
| 2026-12-06 | `observability` | [EKS Golden Signals with Prometheus and Grafana](observability/prometheus-grafana-eks-golden-signals.md) |
| 2026-12-06 | `aws` | [AWS Cost Governance and FinOps Guardrails](aws/aws-cost-governance-finops.md) |
| 2026-12-05 | `cloudflare` | [Cloudflare Workers Edge Routing for Multi-Runtime Origins](cloudflare/cloudflare-workers-multi-runtime-edge.md) |
| 2026-12-04 | `devsecops` | [Automated Trivy Container and IaC Scanning in CI](devsecops/trivy-iac-container-devsecops.md) |
| 2026-12-03 | `kubernetes` | [Zero-Downtime AWS EKS Migration Checklist](kubernetes/eks-zero-downtime-migration.md) |
| 2026-12-02 | `terraform` | [Modular Terraform Remote State and Locking Pattern](terraform/terraform-remote-state-locking.md) |
| 2026-12-02 | `devsecops` | [Keyless AWS Authentication in GitHub Actions via OIDC](devsecops/github-actions-aws-oidc.md) |
| 2026-12-02 | `aws` | [ECS Fargate Deployment Circuit Breaker and Rollback](aws/ecs-fargate-blue-green-rollback.md) |
