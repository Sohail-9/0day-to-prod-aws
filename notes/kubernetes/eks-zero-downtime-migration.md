---
title: Zero-Downtime AWS EKS Migration Checklist
category: kubernetes
published: 2026-12-03
---
# Zero-Downtime AWS EKS Migration Checklist

Operational checklist for migrating production workloads to **AWS EKS** while sustaining 99.9%+ availability.

## 1. Pre-Flight Networking & DNS
- Lower Route 53 / Cloudflare DNS TTLs to `60s` at least 24 hours before cutover.
- Verify VPC CIDR capacity for EKS pod networking (`aws-vpc-cni` secondary CIDRs or prefix delegation enabled).
- Confirm security groups allow health checks from ALB/NLB target groups to pod ports (`target-type: ip`).

## 2. Workload Resilience
- Define `PodDisruptionBudget` (`minAvailable` or `maxUnavailable: 1`) for every stateless deployment.
- Configure `readinessProbe` + `preStop` sleep (`sleep 5`) so endpoints drain from AWS Load Balancer Controller before `SIGTERM` terminates the process.
- Pin critical add-ons (`coredns`, `aws-load-balancer-controller`, `karpenter`) with `PriorityClass` and multi-AZ topology spread constraints.

## 3. Cutover & Rollback
- Shift traffic gradually via weighted DNS or ALB weighted target groups (`10% -> 50% -> 100%`).
- Watch 5xx rate, pod restarts, and CoreDNS latency in CloudWatch / Grafana during each step.
- Keep the previous cluster/ASG warm for 48 hours for instant weighted-DNS rollback.

