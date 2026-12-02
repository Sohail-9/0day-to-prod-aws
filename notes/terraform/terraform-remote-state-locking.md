---
title: Modular Terraform Remote State and Locking Pattern
category: terraform
published: 2026-12-02
---
# Modular Terraform Remote State and Locking Pattern

Standardize multi-environment AWS Terraform roots (`dev`, `staging`, `prod`) with encrypted S3 state and lock enforcement.

## Backend Configuration

```hcl
terraform {
  required_version = ">= 1.10.0"

  backend "s3" {
    bucket       = "org-terraform-state-prod"
    key          = "eks/prod/terraform.tfstate"
    region       = "ap-south-1"
    encrypt      = true
    use_lockfile = true
  }
}
```

## Guardrails
- Enable **S3 Versioning** and **Block Public Access** on the state bucket.
- Separate state files by blast radius (`network/`, `eks/`, `rds/`, `iam/`).
- Run `terraform plan -lock-timeout=5m` in CI on pull requests and `terraform apply` only on protected `main` merges.

