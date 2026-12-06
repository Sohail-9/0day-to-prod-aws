---
title: EKS Golden Signals with Prometheus and Grafana
category: observability
published: 2026-12-06
---
# EKS Golden Signals with Prometheus and Grafana

Track the four golden signals (**Latency, Traffic, Errors, Saturation**) across Kubernetes workloads on AWS EKS.

## Key PromQL Queries

- **Request Error Rate (5xx %):**
  ```promql
  sum(rate(http_requests_total{status=~"5.."}[5m])) / sum(rate(http_requests_total[5m])) * 100
  ```
- **P95 Latency:**
  ```promql
  histogram_quantile(0.95, sum(rate(http_request_duration_seconds_bucket[5m])) by (le, service))
  ```
- **Pod CPU Throttling Ratio:**
  ```promql
  sum(rate(container_cpu_cfs_throttled_periods_total[5m])) by (pod) / sum(rate(container_cpu_cfs_periods_total[5m])) by (pod)
  ```

## Alerting Rule of Thumb
- Alert on **burn rate** and sustained 5xx > 1% for 5 minutes rather than transient single-pod spikes.

