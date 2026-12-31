---
title: Private S3 Static Hosting Behind CloudFront OAC
category: aws
published: 2026-12-31
---
# Private S3 Static Hosting Behind CloudFront OAC

Serve static web assets globally over HTTPS from a completely private S3 bucket using CloudFront Origin Access Control (OAC) and SigV4-signed origin requests.

## S3 Bucket Policy for CloudFront OAC

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowCloudFrontServicePrincipalReadOnly",
      "Effect": "Allow",
      "Principal": {
        "Service": "cloudfront.amazonaws.com"
      },
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::prod-web-assets/*",
      "Condition": {
        "StringEquals": {
          "AWS:SourceArn": "arn:aws:cloudfront::123456789012:distribution/E1234567890ABC"
        }
      }
    }
  ]
}
```

## Best Practices
- Keep S3 Block Public Access enabled on all 4 settings (`BlockPublicAcls`, `IgnorePublicAcls`, `BlockPublicPolicy`, `RestrictPublicBuckets`).
- Pair OAC with a CloudFront Response Headers Policy enforcing `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, and `X-Frame-Options: DENY`.
- Invalidate `/index.html` after deployments while giving hashed assets (`main.<hash>.js`) long `Cache-Control: public, max-age=31536000, immutable` headers.
