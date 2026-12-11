"""Generate ready-to-deploy Terraform and GitHub Actions configs from stacks/."""

from __future__ import annotations

import argparse
import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STACKS_DIR = ROOT / "stacks"

PROJECT_RE = re.compile(r"^[a-z0-9][a-z0-9-]{1,48}$")
GITHUB_REPO_RE = re.compile(r"^[^/\s]+/[^/\s]+$")


def list_stacks(stacks_dir: Path = STACKS_DIR) -> list[str]:
    """Return sorted names of available deployment stacks."""
    if not stacks_dir.exists():
        return []
    return sorted(p.name for p in stacks_dir.iterdir() if p.is_dir() and (p / "main.tf").is_file())


def validate_inputs(project: str, github_repo: str, region: str) -> None:
    """Validate core deployment parameters before generating files."""
    if not PROJECT_RE.match(project):
        raise ValueError(
            f"Invalid project name '{project}'. Use 2-49 lowercase letters, digits, or hyphens."
        )
    if not GITHUB_REPO_RE.match(github_repo):
        raise ValueError(
            f"Invalid github_repo '{github_repo}'. Expected 'owner/repo' format."
        )
    if not region.strip():
        raise ValueError("AWS region must not be empty.")


def render_template(text: str, replacements: dict[str, str]) -> str:
    """Replace {{KEY}} placeholders in a template string."""
    rendered = text
    for key, value in replacements.items():
        rendered = rendered.replace(f"{{{{{key}}}}}", value)
    return rendered


def configure_stack(
    *,
    stack: str,
    project: str,
    region: str,
    github_repo: str,
    output_dir: Path,
    deploy_branch: str = "main",
    container_port: int = 8080,
    cpu: int = 512,
    memory: int = 1024,
    desired_count: int = 2,
    enable_waf: bool = True,
    waf_rate_limit: int = 2000,
    stacks_dir: Path = STACKS_DIR,
    force: bool = False,
) -> Path:
    """Copy a stack template and generate terraform.tfvars + GitHub Actions workflow."""
    available = list_stacks(stacks_dir)
    if stack not in available:
        raise ValueError(f"Unknown stack '{stack}'. Available: {', '.join(available) or 'none'}")

    validate_inputs(project=project, github_repo=github_repo, region=region)
    stack_dir = stacks_dir / stack

    if output_dir.exists() and any(output_dir.iterdir()) and not force:
        raise FileExistsError(
            f"Output directory '{output_dir}' is not empty. Pass --force to overwrite."
        )

    output_dir.mkdir(parents=True, exist_ok=True)
    for item in stack_dir.iterdir():
        if item.is_file() and item.name != "deploy.yml.tmpl":
            shutil.copy2(item, output_dir / item.name)

    vars_text = (stack_dir / "variables.tf").read_text(encoding="utf-8") if (stack_dir / "variables.tf").is_file() else ""
    declared_vars = set(re.findall(r'variable\s+"([^"]+)"', vars_text))

    candidate_vars: list[tuple[str, str]] = [
        ("project_name", f'project_name   = "{project}"'),
        ("aws_region", f'aws_region     = "{region}"'),
        ("github_repo", f'github_repo    = "{github_repo}"'),
        ("deploy_branch", f'deploy_branch  = "{deploy_branch}"'),
        ("container_port", f"container_port = {container_port}"),
        ("cpu", f"cpu            = {cpu}"),
        ("memory", f"memory         = {memory}"),
        ("desired_count", f"desired_count  = {desired_count}"),
        ("enable_waf", f"enable_waf     = {'true' if enable_waf else 'false'}"),
        ("waf_rate_limit", f"waf_rate_limit = {waf_rate_limit}"),
    ]
    tfvars_lines = [line for name, line in candidate_vars if not declared_vars or name in declared_vars]
    if "vpc_id" in declared_vars:
        tfvars_lines.extend(
            [
                "",
                "# Optional: override default VPC networking before terraform apply:",
                '# vpc_id             = "vpc-xxxx"',
                '# subnet_ids         = ["subnet-xxxx", "subnet-yyyy"]',
                '# security_group_ids = ["sg-xxxx"]',
            ]
        )
    (output_dir / "terraform.tfvars").write_text("\n".join(tfvars_lines) + "\n", encoding="utf-8")

    tmpl_path = stack_dir / "deploy.yml.tmpl"
    if tmpl_path.is_file():
        workflow_dir = output_dir / ".github" / "workflows"
        workflow_dir.mkdir(parents=True, exist_ok=True)
        rendered_workflow = render_template(
            tmpl_path.read_text(encoding="utf-8"),
            {
                "PROJECT_NAME": project,
                "AWS_REGION": region,
                "DEPLOY_BRANCH": deploy_branch,
            },
        )
        (workflow_dir / "deploy.yml").write_text(rendered_workflow, encoding="utf-8")

    manifest = {
        "stack": stack,
        "project_name": project,
        "aws_region": region,
        "github_repo": github_repo,
        "deploy_branch": deploy_branch,
        "container_port": container_port,
        "cpu": cpu,
        "memory": memory,
        "desired_count": desired_count,
        "enable_waf": enable_waf,
        "waf_rate_limit": waf_rate_limit,
    }
    (output_dir / ".0day-config.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    return output_dir


def _prompt(label: str, default: str) -> str:
    value = input(f"{label} [{default}]: ").strip()
    return value or default


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Configure a production AWS stack and GitHub Actions auto-deploy workflow."
    )
    parser.add_argument("--list-stacks", action="store_true", help="List available stacks and exit.")
    parser.add_argument("--interactive", action="store_true", help="Prompt interactively for values.")
    parser.add_argument("--stack", default="ecs-fargate-oidc", help="Stack name from stacks/.")
    parser.add_argument("--project", help="Lowercase service/project name (e.g. billing-api).")
    parser.add_argument("--region", default="us-east-1", help="AWS region.")
    parser.add_argument("--github-repo", help="GitHub repository (owner/repo).")
    parser.add_argument("--branch", default="main", help="Git branch for OIDC auto-deploy.")
    parser.add_argument("--port", type=int, default=8080, help="Container port.")
    parser.add_argument("--cpu", type=int, default=512, help="Fargate CPU units.")
    parser.add_argument("--memory", type=int, default=1024, help="Fargate memory in MiB.")
    parser.add_argument("--desired-count", type=int, default=2, help="Desired Fargate task count.")
    parser.add_argument("--disable-waf", action="store_true", help="Skip AWS WAFv2 Web ACL.")
    parser.add_argument("--waf-rate-limit", type=int, default=2000, help="WAF IP rate limit.")
    parser.add_argument("--output", help="Output directory for generated Terraform + CI files.")
    parser.add_argument("--force", action="store_true", help="Overwrite non-empty output directory.")
    args = parser.parse_args()

    if args.list_stacks:
        for name in list_stacks():
            print(name)
        return

    if args.interactive:
        available = list_stacks()
        default_stack = args.stack if args.stack in available else (available[0] if available else "")
        stack = _prompt(f"Stack ({', '.join(available)})", default_stack)
        project = _prompt("Project name (lowercase, hyphens allowed)", args.project or "my-api")
        region = _prompt("AWS region", args.region)
        github_repo = _prompt("GitHub repo (owner/repo)", args.github_repo or "owner/repo")
        branch = _prompt("Deploy branch", args.branch)
        port = int(_prompt("Container port", str(args.port)))
        enable_waf = _prompt("Enable AWS WAFv2 rate limiting? (y/n)", "y").lower().startswith("y")
        out_dir = Path(_prompt("Output directory", args.output or f"./generated/{project}"))
    else:
        if not args.project or not args.github_repo:
            parser.error("--project and --github-repo are required unless --interactive or --list-stacks is used.")
        stack = args.stack
        project = args.project
        region = args.region
        github_repo = args.github_repo
        branch = args.branch
        port = args.port
        enable_waf = not args.disable_waf
        out_dir = Path(args.output or f"./generated/{project}")

    dest = configure_stack(
        stack=stack,
        project=project,
        region=region,
        github_repo=github_repo,
        output_dir=out_dir,
        deploy_branch=branch,
        container_port=port,
        cpu=args.cpu,
        memory=args.memory,
        desired_count=args.desired_count,
        enable_waf=enable_waf,
        waf_rate_limit=args.waf_rate_limit,
        force=args.force,
    )

    print(f"Generated '{stack}' stack in: {dest}")
    print("Next steps:")
    print(f"  1. Set subnet_ids and security_group_ids in {dest / 'terraform.tfvars'}")
    print(f"  2. cd {dest} && terraform init && terraform plan && terraform apply")
    print("  3. Set GitHub Actions secret AWS_DEPLOY_ROLE_ARN to the Terraform output 'github_deploy_role_arn'")


if __name__ == "__main__":
    main()

