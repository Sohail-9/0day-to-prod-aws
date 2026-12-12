# Stack: `lambda-api-oidc`

Serverless AWS API stack combining:
- **Keyless GitHub Actions OIDC** (`aws_iam_openid_connect_provider` + scoped Lambda deploy role)
- **AWS Lambda (`arm64` Graviton2)** with day-0 bootstrap zip and 30-day CloudWatch Log retention
- **Amazon API Gateway v2 HTTP API** wired with `$default` auto-deploy stage

## Generate With AI or CLI

```bash
python3 scripts/configure.py \
  --stack lambda-api-oidc \
  --project webhook-api \
  --region us-east-1 \
  --github-repo your-org/webhook-api \
  --output ./generated/webhook-api
```

## Deploy

1. Run `terraform init && terraform plan && terraform apply`.
2. Copy `github_deploy_role_arn` into your GitHub repository secret `AWS_DEPLOY_ROLE_ARN`.
3. Push to your deploy branch to trigger `.github/workflows/deploy.yml`.

