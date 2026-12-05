---
title: Cloudflare Workers Edge Routing for Multi-Runtime Origins
category: cloudflare
published: 2026-12-05
---
# Cloudflare Workers Edge Routing for Multi-Runtime Origins

Use a lightweight Cloudflare Worker as an edge router in front of AWS ECS/Fargate, AWS Lambda, and static S3/R2 origins.

## Pattern
- Route `/api/*` to AWS ALB (ECS/Fargate) with origin keep-alive and regional failover headers.
- Route `/webhooks/*` to AWS Lambda Function URLs or API Gateway for bursty, event-driven traffic.
- Enforce rate limiting, JWT pre-validation, and security headers at the edge before requests hit AWS compute.

## Why It Matters
- Reduces origin egress and compute costs by absorbing bots, health probes, and invalid auth at the edge.
- Enables instant canary/blue-green traffic splitting across AWS regions via Worker KV config.

