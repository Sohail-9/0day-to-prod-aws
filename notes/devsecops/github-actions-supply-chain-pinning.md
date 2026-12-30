---
title: Hardening GitHub Actions Workflows with SHA Pinning
category: devsecops
published: 2026-12-30
---
# Hardening GitHub Actions Workflows with SHA Pinning

Mitigate third-party GitHub Actions supply-chain compromises by pinning actions to full commit SHAs and enforcing minimal `GITHUB_TOKEN` permissions.

## Hardened Workflow Pattern

```yaml
permissions: read-all

jobs:
  build:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      id-token: write
    steps:
      - uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2
      - uses: aws-actions/configure-aws-credentials@e3dd6a429d7300a6a4c196c26e071d42e0343502 # v4.0.2
        with:
          role-to-assume: ${{ secrets.AWS_DEPLOY_ROLE_ARN }}
          aws-region: us-east-1
```

## Security Checklist
- Set top-level `permissions: read-all` (or `{}`) and grant `write` scopes only on the specific job that needs them.
- Pin third-party actions to full 40-character commit SHAs instead of mutable tags like `@v4` or `@main`.
- Enable Dependabot for `github-actions` so pinned SHAs still receive automated security update PRs.
- Never interpolate untrusted PR titles, branch names, or issue bodies directly inside `run:` shell blocks.
