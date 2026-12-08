---
title: EKS Karpenter NodePool Consolidation and Spot Fallback
category: kubernetes
published: 2026-12-08
---
# EKS Karpenter NodePool Consolidation and Spot Fallback

Right-size Amazon EKS compute automatically using Karpenter `NodePool` consolidation with multi-instance-family Spot capacity and On-Demand fallback.

## NodePool Manifest

```yaml
apiVersion: karpenter.sh/v1
kind: NodePool
metadata:
  name: general-purpose
spec:
  template:
    spec:
      requirements:
        - key: kubernetes.io/arch
          operator: In
          values: ["amd64", "arm64"]
        - key: karpenter.sh/capacity-type
          operator: In
          values: ["spot", "on-demand"]
        - key: karpenter.k8s.aws/instance-category
          operator: In
          values: ["c", "m", "r"]
        - key: karpenter.k8s.aws/instance-generation
          operator: Gt
          values: ["5"]
      nodeClassRef:
        group: karpenter.k8s.aws
        kind: EC2NodeClass
        name: default
  disruption:
    consolidationPolicy: WhenEmptyOrUnderutilized
    consolidateAfter: 30s
  limits:
    cpu: 200
```

## Best Practices
- Pair `WhenEmptyOrUnderutilized` with `PodDisruptionBudget` on stateful or latency-sensitive deployments so consolidation respects availability.
- Enable the SQS interruption queue so Karpenter cordons and drains Spot nodes on 2-minute EC2 interruption warnings.
- Keep system-critical add-ons (`coredns`, `aws-load-balancer-controller`) on a dedicated On-Demand `NodePool`.

