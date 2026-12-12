output "github_deploy_role_arn" {
  description = "IAM Role ARN to set as AWS_DEPLOY_ROLE_ARN in GitHub Actions"
  value       = aws_iam_role.github_deploy.arn
}

output "api_endpoint" {
  description = "Public HTTP API endpoint URL"
  value       = aws_apigatewayv2_api.http.api_endpoint
}

output "lambda_function_name" {
  description = "Deployed Lambda function name"
  value       = aws_lambda_function.api.function_name
}

