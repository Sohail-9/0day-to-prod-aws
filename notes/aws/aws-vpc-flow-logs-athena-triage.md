---
title: VPC Flow Logs Triage with Amazon Athena Partition Projection
category: aws
published: 2026-12-11
---
# VPC Flow Logs Triage with Amazon Athena Partition Projection

Query rejected packets and unexpected egress spikes across multi-AZ VPCs in seconds using Parquet VPC Flow Logs and Athena partition projection.

## Athena Table Snippet

```sql
CREATE EXTERNAL TABLE IF NOT EXISTS vpc_flow_logs (
  version int,
  account_id string,
  interface_id string,
  srcaddr string,
  dstaddr string,
  srcport int,
  dstport int,
  protocol int,
  packets bigint,
  bytes bigint,
  start bigint,
  end bigint,
  action string,
  log_status string
)
PARTITIONED BY (date string)
STORED AS PARQUET
LOCATION 's3://prod-network-logs/AWSLogs/123456789012/vpcflowlogs/us-east-1/'
TBLPROPERTIES (
  'projection.enabled'='true',
  'projection.date.type'='date',
  'projection.date.format'='yyyy/MM/dd',
  'projection.date.range'='2026/01/01,NOW',
  'storage.location.template'='s3://prod-network-logs/AWSLogs/123456789012/vpcflowlogs/us-east-1/${date}'
);
```

## Triage Query

```sql
SELECT srcaddr, dstaddr, dstport, COUNT(*) AS rejected_flows
FROM vpc_flow_logs
WHERE date >= '2026/12/01' AND action = 'REJECT'
GROUP BY srcaddr, dstaddr, dstport
ORDER BY rejected_flows DESC
LIMIT 25;
```

## Best Practices
- Deliver VPC Flow Logs in `PARQUET` format with hourly partitions to cut Athena scan costs by 70%+.
- Always filter on `date` in `WHERE` clauses so partition projection prunes S3 prefixes before scanning.

