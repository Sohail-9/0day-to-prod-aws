---
title: Safe EKS Node Group Upgrades with PodDisruptionBudgets
category: kubernetes
published: 2026-12-26
---
# Safe EKS Node Group Upgrades with PodDisruptionBudgets

Prevent service outages during Amazon EKS AMI updates and Kubernetes minor version upgrades by pairing `PodDisruptionBudget` with `topologySpreadConstraints`.

## Manifest Snippet

```yaml
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: payments-api-pdb
spec:
  minAvailable: "50%"
  selector:
    matchLabels:
      app: payments-api
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: payments-api
spec:
  replicas: 4
  template:
    spec:
      topologySpreadConstraints:
        - maxSkew: 1
          topologyKey: topology.kubernetes.io/zone
          whenUnsatisfiable: DoNotSchedule
          labelSelector:
            matchLabels:
              app: payments-api
```

## Upgrade Checklist
- Never set `minAvailable: 100%` or `maxUnavailable: 0` on a PDB—node drains will hang indefinitely.
- Add `preStop` sleep hooks (`sleep 10`) alongside readiness probes so ALB target deregistration completes before `SIGTERM`.
- Verify `kubectl get pdb -A` shows `ALLOWED DISRUPTIONS >= 1` before starting a rolling node group update.
