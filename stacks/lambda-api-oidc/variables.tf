variable "project_name" {
  description = "Short lowercase identifier for the Lambda API (e.g. billing-api)"
  type        = string
}

variable "aws_region" {
  description = "AWS region to deploy into"
  type        = string
  default     = "us-east-1"
}

variable "github_repo" {
  description = "GitHub repository allowed to assume the deploy role (owner/repo)"
  type        = string
}

variable "deploy_branch" {
  description = "Git branch allowed to trigger OIDC deployments"
  type        = string
  default     = "main"
}

variable "lambda_runtime" {
  description = "AWS Lambda runtime identifier"
  type        = string
  default     = "nodejs22.x"
}

variable "lambda_handler" {
  description = "Lambda handler entrypoint"
  type        = string
  default     = "index.handler"
}

variable "memory" {
  description = "Lambda memory allocation in MiB"
  type        = number
  default     = 512
}

