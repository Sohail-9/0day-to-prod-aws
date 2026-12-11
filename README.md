# 0day-to-prod-aws

Production **Cloud & DevOps Runbooks, IaC Patterns, and Security Checklists** by [@Sohail-9](https://github.com/Sohail-9).

Practical field notes from architecting and operating high-availability **AWS** (`EKS`, `ECS/Fargate`, `Lambda`, `VPC`, `IAM`), **Terraform**, **Cloudflare Workers**, and **DevSecOps** pipelines.

## Published Runbooks

Browse the full index in [notes/INDEX.md](notes/INDEX.md):

- **Kubernetes / EKS:** Zero-downtime migrations, PodDisruptionBudgets, graceful draining, CoreDNS & ALB target group tuning
- **DevSecOps:** Keyless GitHub Actions AWS OIDC federation, least-privilege IAM, Trivy container & IaC scanning
- **Terraform & AWS:** Remote state locking, ECS/Fargate deployment circuit breakers, FinOps cost guardrails
- **Edge & Observability:** Cloudflare Workers multi-runtime routing, Prometheus/Grafana golden signals

## AI-Guided Auto-Deploy (`stacks/`)

Generate a ready-to-deploy AWS Terraform stack + keyless GitHub Actions OIDC workflow using an AI agent (see [AGENTS.md](AGENTS.md)) or the CLI directly:

```bash
# List available stacks
python3 scripts/configure.py --list-stacks

# Interactive human wizard
python3 scripts/configure.py --interactive

# Non-interactive / AI-agent mode
python3 scripts/configure.py \
  --stack ecs-fargate-oidc \
  --project billing-api \
  --region us-east-1 \
  --github-repo Sohail-9/billing-api \
  --output ./generated/billing-api
```

## Repository Structure

```text
.
├── AGENTS.md        # Instructions for AI coding agents to configure & deploy stacks
├── config/          # Profile and repository audit configuration
├── notes/           # Published Cloud & DevOps runbooks and INDEX.md
├── reports/         # Repository metadata & documentation audit
├── scripts/         # Stack configurator, docs indexer, and repo metadata checks
├── stacks/          # Parameterized Terraform + GitHub Actions auto-deploy stacks
└── tests/           # Unit tests
```

## Local Utilities

```bash
# Run unit tests
python3 -m unittest discover -s tests -v

# Audit public repository metadata (descriptions, topics, licenses)
python3 scripts/audit_repos.py --username Sohail-9
```
