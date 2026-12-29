---
title: Routing High-Severity AWS GuardDuty Findings via EventBridge
category: observability
published: 2026-12-29
---
# Routing High-Severity AWS GuardDuty Findings via EventBridge

Stream high-severity AWS GuardDuty threat detections (`severity >= 7.0`) directly to SNS, PagerDuty, or Slack within seconds using EventBridge rules.

## EventBridge Event Pattern

```json
{
  "source": ["aws.guardduty"],
  "detail-type": ["GuardDuty Finding"],
  "detail": {
    "severity": [
      { "numeric": [">=", 7] }
    ]
  }
}
```

## Input Transformer (Clean Alert Payload)

```json
{
  "InputPathsMap": {
    "account": "$.account",
    "region": "$.region",
    "severity": "$.detail.severity",
    "title": "$.detail.title",
    "type": "$.detail.type"
  },
  "InputTemplate": "\"[GuardDuty HIGH] <title> | Type: <type> | Severity: <severity> | Account: <account> (<region>)\""
}
```

## Operational Checklist
- Route `severity >= 7.0` to on-call paging and `4.0–6.9` to a daily triage channel to avoid alert fatigue.
- Use `aws guardduty create-sample-findings` in a sandbox account to test the EventBridge -> SNS delivery path end-to-end.
- Aggregate findings across all member accounts into a dedicated Security Tooling account via GuardDuty delegated admin.
