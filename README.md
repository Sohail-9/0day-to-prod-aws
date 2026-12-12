# 0day-to-prod-aws

Production AWS Terraform stacks, keyless GitHub Actions OIDC pipelines, and Cloud/DevOps runbooks.

## Available Stacks

| Stack | Provisioned Resources | Source |
| :--- | :--- | :--- |
| `ecs-fargate-oidc` | GitHub OIDC IAM role, ECR (scan-on-push + lifecycle), ECS Fargate with deployment circuit breaker, ALB + target group, default VPC fallback, optional AWS WAFv2 rate limiting | [stacks/ecs-fargate-oidc](stacks/ecs-fargate-oidc) |
| `lambda-api-oidc` | GitHub OIDC IAM role, Graviton2 (`arm64`) Lambda with day-0 bootstrap zip, CloudWatch Logs, API Gateway v2 HTTP API (`$default` stage) | [stacks/lambda-api-oidc](stacks/lambda-api-oidc) |

## Quickstart

### 1. Generate a Stack

Run the configurator interactively, via CLI flags, or let any AI coding agent follow [AGENTS.md](AGENTS.md):

```bash
# List available stacks
python3 scripts/configure.py --list-stacks

# Interactive mode
python3 scripts/configure.py --interactive

# Non-interactive / AI-agent mode
python3 scripts/configure.py \
  --stack ecs-fargate-oidc \
  --project billing-api \
  --region us-east-1 \
  --github-repo your-org/billing-api \
  --output ./generated/billing-api
```

### 2. Deploy

```bash
cd generated/billing-api
terraform init
terraform plan
terraform apply
```

Set `AWS_DEPLOY_ROLE_ARN` in your target GitHub repository secrets to the `github_deploy_role_arn` Terraform output. Subsequent pushes to your deploy branch trigger `.github/workflows/deploy.yml` via OIDC with no static AWS keys.

## Runbooks

Field notes and checklists for EKS, ECS/Fargate, Terraform, DevSecOps, and observability live in [notes/INDEX.md](notes/INDEX.md). Queued notes in [backlog/](backlog) are promoted automatically via [portfolio-ops.yml](.github/workflows/portfolio-ops.yml).

## Verification

```bash
# Unit tests
python3 -m unittest discover -s tests -v

# Terraform formatting & validation
terraform fmt -check -recursive stacks/
terraform -chdir=stacks/ecs-fargate-oidc init -backend=false && terraform -chdir=stacks/ecs-fargate-oidc validate
terraform -chdir=stacks/lambda-api-oidc init -backend=false && terraform -chdir=stacks/lambda-api-oidc validate
```

## Contributing

Pull requests for new stacks, security improvements, and runbooks are welcome. CI automatically runs Python unit tests and `terraform fmt`/`validate` on all stacks.

## License

[MIT](LICENSE)
