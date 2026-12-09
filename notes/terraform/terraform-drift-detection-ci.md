---
title: Scheduled Terraform Drift Detection in GitHub Actions
category: terraform
published: 2026-12-09
---
# Scheduled Terraform Drift Detection in GitHub Actions

Catch out-of-band AWS console changes early by running non-destructive `terraform plan -detailed-exitcode` checks on a daily schedule.

## Workflow Snippet

```yaml
on:
  schedule:
    - cron: "30 6 * * 1-5"

jobs:
  drift-check:
    runs-on: ubuntu-latest
    permissions:
      id-token: write
      contents: read
    steps:
      - uses: actions/checkout@v4
      - uses: hashicorp/setup-terraform@v3
      - name: Check for infrastructure drift
        id: plan
        continue-on-error: true
        run: terraform plan -no-color -detailed-exitcode -lock=false
      - name: Fail on unexpected drift (exit code 2)
        if: steps.plan.outputs.exitcode == '2'
        run: |
          echo "::warning::Infrastructure drift detected. Review plan output before next apply."
          exit 1
```

## Best Practices
- Use `-lock=false` on read-only drift checks so scheduled jobs never block urgent PR applies.
- Separate exit code `1` (provider/auth failure) from exit code `2` (actual state drift) for cleaner alerting.
- Pair drift alerts with AWS CloudTrail `AssumeRole` logs to identify who modified the resource out-of-band.

