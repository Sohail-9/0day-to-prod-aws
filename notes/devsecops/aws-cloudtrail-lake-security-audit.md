---
title: Auditing IAM Privilege Escalation with AWS CloudTrail Lake
category: devsecops
published: 2026-12-27
---
# Auditing IAM Privilege Escalation with AWS CloudTrail Lake

Detect unexpected IAM policy attachments, inline role edits, and root account activity in seconds using CloudTrail Lake SQL queries.

## CloudTrail Lake Query

```sql
SELECT
  eventTime,
  userIdentity.arn AS actor,
  eventName,
  sourceIPAddress,
  requestParameters
FROM
  YOUR_EVENT_DATA_STORE_ID
WHERE
  eventSource = 'iam.amazonaws.com'
  AND eventName IN (
    'AttachUserPolicy',
    'AttachRolePolicy',
    'PutRolePolicy',
    'CreateAccessKey',
    'UpdateAssumeRolePolicy'
  )
  AND eventTime >= TIMESTAMP '2026-12-01 00:00:00'
ORDER BY
  eventTime DESC
LIMIT 50;
```

## Best Practices
- Alert immediately on any `userIdentity.type = 'Root'` API call outside break-glass maintenance windows.
- Combine `CreateAccessKey` detection with AWS Config rules that flag long-lived IAM user keys.
- Retain security-relevant CloudTrail Lake event data stores for at least 365 days for forensic investigations.
