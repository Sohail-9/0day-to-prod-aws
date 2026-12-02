---
title: Keyless AWS Authentication in GitHub Actions via OIDC
category: devsecops
published: 2026-12-02
---
# Keyless AWS Authentication in GitHub Actions via OIDC

Eliminate long-lived `AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY` secrets by federating GitHub Actions with AWS IAM OIDC.

## IAM Trust Policy (Least Privilege)

Scope the `sub` claim to a specific repository and branch/environment:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Principal": {
        "Federated": "arn:aws:iam::<ACCOUNT_ID>:oidc-provider/token.actions.githubusercontent.com"
      },
      "Action": "sts:AssumeRoleWithWebIdentity",
      "Condition": {
        "StringEquals": {
          "token.actions.githubusercontent.com:aud": "sts.amazonaws.com"
        },
        "StringLike": {
          "token.actions.githubusercontent.com:sub": "repo:Sohail-9/*:ref:refs/heads/main"
        }
      }
    }
  ]
}
```

## GitHub Actions Step

```yaml
permissions:
  id-token: write
  contents: read

steps:
  - uses: aws-actions/configure-aws-credentials@v4
    with:
      role-to-assume: arn:aws:iam::<ACCOUNT_ID>:role/github-actions-deploy
      aws-region: ap-south-1
```

