"""Unit tests for the AI-guided stack configurator."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from configure import configure_stack, list_stacks  # noqa: E402


class TestStackConfigurator(unittest.TestCase):
    def test_list_stacks_includes_supported_stacks(self) -> None:
        stacks = list_stacks()
        self.assertIn("ecs-fargate-oidc", stacks)
        self.assertIn("lambda-api-oidc", stacks)

    def test_configure_lambda_stack_omits_ecs_only_vars(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "webhook-api"
            dest = configure_stack(
                stack="lambda-api-oidc",
                project="webhook-api",
                region="us-west-2",
                github_repo="Sohail-9/webhook-api",
                output_dir=out_dir,
            )
            tfvars = (dest / "terraform.tfvars").read_text(encoding="utf-8")
            self.assertIn('project_name   = "webhook-api"', tfvars)
            self.assertNotIn("container_port", tfvars)
            self.assertNotIn("enable_waf", tfvars)
            workflow = (dest / ".github" / "workflows" / "deploy.yml").read_text(encoding="utf-8")
            self.assertIn("name: Deploy webhook-api to AWS Lambda", workflow)

    def test_configure_stack_generates_terraform_and_workflow(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "billing-api"
            dest = configure_stack(
                stack="ecs-fargate-oidc",
                project="billing-api",
                region="eu-west-1",
                github_repo="Sohail-9/billing-api",
                output_dir=out_dir,
                deploy_branch="production",
                container_port=3000,
                enable_waf=False,
            )

            self.assertEqual(dest, out_dir)
            self.assertTrue((dest / "main.tf").is_file())
            self.assertTrue((dest / "variables.tf").is_file())
            self.assertTrue((dest / "outputs.tf").is_file())

            tfvars = (dest / "terraform.tfvars").read_text(encoding="utf-8")
            self.assertIn('project_name   = "billing-api"', tfvars)
            self.assertIn('aws_region     = "eu-west-1"', tfvars)
            self.assertIn('github_repo    = "Sohail-9/billing-api"', tfvars)
            self.assertIn("container_port = 3000", tfvars)
            self.assertIn("enable_waf     = false", tfvars)

            workflow = (dest / ".github" / "workflows" / "deploy.yml").read_text(encoding="utf-8")
            self.assertIn("name: Deploy billing-api to AWS ECS", workflow)
            self.assertIn("AWS_REGION: eu-west-1", workflow)
            self.assertIn("branches: [production]", workflow)
            self.assertNotIn("{{PROJECT_NAME}}", workflow)
            self.assertNotIn("{{AWS_REGION}}", workflow)
            self.assertNotIn("{{DEPLOY_BRANCH}}", workflow)

            manifest = json.loads((dest / ".0day-config.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["stack"], "ecs-fargate-oidc")
            self.assertEqual(manifest["project_name"], "billing-api")

    def test_invalid_inputs_raise_value_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "bad"
            with self.assertRaises(ValueError):
                configure_stack(
                    stack="nonexistent-stack",
                    project="billing-api",
                    region="us-east-1",
                    github_repo="Sohail-9/billing-api",
                    output_dir=out_dir,
                )
            with self.assertRaises(ValueError):
                configure_stack(
                    stack="ecs-fargate-oidc",
                    project="Invalid_Name",
                    region="us-east-1",
                    github_repo="Sohail-9/billing-api",
                    output_dir=out_dir,
                )
            with self.assertRaises(ValueError):
                configure_stack(
                    stack="ecs-fargate-oidc",
                    project="billing-api",
                    region="us-east-1",
                    github_repo="not-a-slug",
                    output_dir=out_dir,
                )
