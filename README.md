# 0day-to-prod-aws

Production AWS & DevOps runbooks, keyless GitHub Actions OIDC patterns, and security checklists.

## Runbooks

Field notes and checklists for EKS, ECS/Fargate, DevSecOps, Cloudflare Workers, and observability live in [notes/INDEX.md](notes/INDEX.md). Queued notes in [backlog/](backlog) are promoted automatically via [portfolio-ops.yml](.github/workflows/portfolio-ops.yml).

## Verification

```bash
python3 -m unittest discover -s tests -v
```

## License

[MIT](LICENSE)
