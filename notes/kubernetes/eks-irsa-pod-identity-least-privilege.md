---
title: Migrating EKS Workloads from IRSA to EKS Pod Identity
category: kubernetes
published: 2026-12-11
---
# Migrating EKS Workloads from IRSA to EKS Pod Identity

Simplify cross-cluster IAM role management on Amazon EKS by replacing per-cluster OIDC trust policies with EKS Pod Identity associations.

## Terraform Pattern

```hcl
resource "aws_eks_addon" "pod_identity" {
  cluster_name = var.cluster_name
  addon_name   = "eks-pod-identity-agent"
}

resource "aws_iam_role" "orders_service" {
  name = "eks-orders-service-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Effect    = "Allow"
      Principal = { Service = "pods.eks.amazonaws.com" }
      Action    = ["sts:AssumeRole", "sts:TagSession"]
    }]
  })
}

resource "aws_eks_pod_identity_association" "orders_service" {
  cluster_name    = var.cluster_name
  namespace       = "orders"
  service_account = "orders-api"
  role_arn        = aws_iam_role.orders_service.arn
}
```

## Migration Checklist
- Verify application AWS SDKs are updated to versions supporting `AWS_CONTAINER_CREDENTIALS_FULL_URI`.
- Roll out `eks-pod-identity-agent` DaemonSet first and confirm pods are `Running` on every node group.
- Remove the legacy `eks.amazonaws.com/role-arn` ServiceAccount annotation once CloudTrail confirms `pods.eks.amazonaws.com` session tags.

