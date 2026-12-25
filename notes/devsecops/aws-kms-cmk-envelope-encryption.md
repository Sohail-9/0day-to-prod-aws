---
title: Envelope Encryption with AWS KMS Customer Managed Keys
category: devsecops
published: 2026-12-25
---
# Envelope Encryption with AWS KMS Customer Managed Keys

Protect S3 buckets, EBS volumes, and Secrets Manager entries using dedicated Customer Managed Keys (CMKs) with automatic annual rotation and strict key policies.

## CloudFormation Pattern

```yaml
AppDataKey:
  Type: AWS::KMS::Key
  Properties:
    Description: CMK for production application data
    EnableKeyRotation: true
    KeyPolicy:
      Version: "2012-10-17"
      Statement:
        - Sid: AllowRootAdmin
          Effect: Allow
          Principal:
            AWS: !Sub arn:aws:iam::${AWS::AccountId}:root
          Action: kms:*
          Resource: "*"
        - Sid: AllowAppServiceUse
          Effect: Allow
          Principal:
            AWS: !GetAtt AppTaskRole.Arn
          Action:
            - kms:Decrypt
            - kms:GenerateDataKey
          Resource: "*"
```

## Operational Checklist
- Always enable `EnableKeyRotation: true` on symmetric CMKs.
- Separate key administration (`kms:Create*`, `kms:PutKeyPolicy`) from cryptographic usage (`kms:Decrypt`, `kms:GenerateDataKey`).
- Use `kms:ViaService` conditions to restrict key usage to specific AWS services like `s3.us-east-1.amazonaws.com`.
