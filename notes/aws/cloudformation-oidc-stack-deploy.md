---
title: Keyless CloudFormation Deployments with GitHub Actions OIDC
category: aws
published: 2026-12-24
---
# Keyless CloudFormation Deployments with GitHub Actions OIDC

Deploy AWS infrastructure natively with CloudFormation and GitHub Actions OIDC—no third-party IaC state servers or static IAM access keys required.

## Workflow Snippet

```yaml
permissions:
  id-token: write
  contents: read

steps:
  - uses: actions/checkout@v4
  - uses: aws-actions/configure-aws-credentials@v4
    with:
      role-to-assume: ${{ secrets.AWS_DEPLOY_ROLE_ARN }}
      aws-region: us-east-1

  - name: Deploy CloudFormation stack
    run: |
      aws cloudformation deploy \
        --stack-name prod-api-stack \
        --template-file infra/template.yaml \
        --capabilities CAPABILITY_NAMED_IAM \
        --no-fail-on-empty-changeset
```

## Best Practices
- Pass `--no-fail-on-empty-changeset` so idempotent CI runs succeed cleanly when no template changes exist.
- Scope the CloudFormation execution role with an IAM permission boundary rather than granting `AdministratorAccess`.
- Enable termination protection on production stacks (`aws cloudformation update-termination-protection --enable-termination-protection`).
