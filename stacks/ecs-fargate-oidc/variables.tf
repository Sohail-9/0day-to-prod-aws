variable "project_name" {
  description = "Short lowercase identifier for the service (e.g. billing-api)"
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

variable "container_port" {
  description = "Port exposed by the application container"
  type        = number
  default     = 8080
}

variable "cpu" {
  description = "Fargate task CPU units (256, 512, 1024, 2048, 4096)"
  type        = number
  default     = 512
}

variable "memory" {
  description = "Fargate task memory in MiB"
  type        = number
  default     = 1024
}

variable "desired_count" {
  description = "Number of Fargate tasks to run"
  type        = number
  default     = 2
}

variable "vpc_id" {
  description = "VPC ID (leave empty to use the account default VPC)"
  type        = string
  default     = ""
}

variable "subnet_ids" {
  description = "VPC subnet IDs for ALB and ECS tasks (leave empty to use default VPC subnets)"
  type        = list(string)
  default     = []
}

variable "security_group_ids" {
  description = "Optional custom security group IDs for ECS tasks"
  type        = list(string)
  default     = []
}

variable "health_check_path" {
  description = "HTTP health check path for the ALB target group"
  type        = string
  default     = "/"
}

variable "assign_public_ip" {
  description = "Assign public IP to Fargate tasks (true for default/public subnets)"
  type        = bool
  default     = true
}

variable "enable_waf" {
  description = "Provision an AWS WAFv2 regional Web ACL with IP rate limiting"
  type        = bool
  default     = true
}

variable "waf_rate_limit" {
  description = "Requests per 5-minute window per IP before WAF blocks"
  type        = number
  default     = 2000
}

