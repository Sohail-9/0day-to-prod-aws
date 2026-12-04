---
title: Automated Trivy Container and IaC Scanning in CI
category: devsecops
published: 2026-12-04
---
# Automated Trivy Container and IaC Scanning in CI

Embed security scanning into GitHub Actions so vulnerable base images and Terraform misconfigurations fail fast before deployment.

## Workflow Snippet

```yaml
- name: Scan Terraform IaC
  uses: aquasecurity/trivy-action@master
  with:
    scan-type: config
    scan-ref: ./infra
    severity: CRITICAL,HIGH
    exit-code: "1"

- name: Scan Container Image
  uses: aquasecurity/trivy-action@master
  with:
    image-ref: "${{ env.ECR_REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }}"
    format: sarif
    output: trivy-results.sarif
    severity: CRITICAL,HIGH
    exit-code: "1"
```

## Best Practices
- Pin minimal base images (`distroless` or `alpine` with digest) to minimize CVE surface.
- Upload `trivy-results.sarif` to GitHub Code Scanning for centralized vulnerability tracking.

