# cloudcraft-runbooks

Production **Cloud & DevOps Runbooks, IaC Patterns, and Security Checklists** by [@Sohail-9](https://github.com/Sohail-9).

Practical field notes from architecting and operating high-availability **AWS** (`EKS`, `ECS/Fargate`, `Lambda`, `VPC`, `IAM`), **Terraform**, **Cloudflare Workers**, and **DevSecOps** pipelines.

## Published Runbooks

Browse the full index in [notes/INDEX.md](notes/INDEX.md):

- **Kubernetes / EKS:** Zero-downtime migrations, PodDisruptionBudgets, graceful draining, CoreDNS & ALB target group tuning
- **DevSecOps:** Keyless GitHub Actions AWS OIDC federation, least-privilege IAM, Trivy container & IaC scanning
- **Terraform & AWS:** Remote state locking, ECS/Fargate deployment circuit breakers, FinOps cost guardrails
- **Edge & Observability:** Cloudflare Workers multi-runtime routing, Prometheus/Grafana golden signals

## Repository Structure

```text
.
├── config/          # Profile and repository audit configuration
├── notes/           # Published Cloud & DevOps runbooks and INDEX.md
├── reports/         # Repository metadata & documentation audit
├── scripts/         # Utility scripts for docs indexing and repo metadata checks
└── tests/           # Unit tests
```

## Local Utilities

```bash
# Run unit tests
python3 -m unittest discover -s tests -v

# Audit public repository metadata (descriptions, topics, licenses)
python3 scripts/audit_repos.py --username Sohail-9
```
