# Stack: `ecs-fargate-oidc`

Production-ready AWS deployment stack combining:
- **Keyless GitHub Actions OIDC** (`aws_iam_openid_connect_provider` + scoped deploy role)
- **Amazon ECR** with image scanning and 15-image lifecycle cleanup
- **Amazon ECS Fargate** with Container Insights and automatic `deployment_circuit_breaker` rollback
- **Optional AWS WAFv2** regional rate-based Web ACL

## Generate With AI or CLI

```bash
python3 scripts/configure.py \
  --stack ecs-fargate-oidc \
  --project billing-api \
  --region us-east-1 \
  --github-repo your-org/billing-api \
  --port 8080 \
  --output ./generated/billing-api
```

## Deploy

1. Update `subnet_ids` and `security_group_ids` in `terraform.tfvars`.
2. Run `terraform init && terraform plan && terraform apply`.
3. Copy the `github_deploy_role_arn` output into your GitHub repository secret `AWS_DEPLOY_ROLE_ARN`.
4. Push to your deploy branch to trigger `.github/workflows/deploy.yml`.

