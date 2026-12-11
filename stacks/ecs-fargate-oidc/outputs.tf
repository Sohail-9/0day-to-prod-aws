output "github_deploy_role_arn" {
  description = "IAM Role ARN to set as AWS_DEPLOY_ROLE_ARN in GitHub Actions"
  value       = aws_iam_role.github_deploy.arn
}

output "ecr_repository_url" {
  description = "ECR repository URL for container pushes"
  value       = aws_ecr_repository.app.repository_url
}

output "ecs_cluster_name" {
  description = "ECS cluster name"
  value       = aws_ecs_cluster.main.name
}

output "ecs_service_name" {
  description = "ECS service name"
  value       = aws_ecs_service.app.name
}

output "alb_dns_name" {
  description = "Public DNS name of the Application Load Balancer"
  value       = aws_lb.main.dns_name
}

output "waf_web_acl_arn" {
  description = "WAFv2 Web ACL ARN (null when enable_waf is false)"
  value       = var.enable_waf ? aws_wafv2_web_acl.api[0].arn : null
}

