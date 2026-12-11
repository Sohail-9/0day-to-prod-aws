# AI Agent Guide — `0day-to-prod-aws`

This repository is designed so any AI coding agent (Antigravity, Claude Code, Cursor, Codex, GitHub Copilot) can help an engineer go from zero to a production AWS deployment without hardcoding static credentials.

## When a User Wants to Configure or Deploy a Stack

1. **Discover available stacks:**
   ```bash
   python3 scripts/configure.py --list-stacks
   ```

2. **Collect the minimum required inputs from the user** (do not invent them):
   - `stack`: e.g. `ecs-fargate-oidc`
   - `project`: lowercase service name (e.g. `billing-api`)
   - `region`: AWS region (default `us-east-1`)
   - `github-repo`: target `owner/repo` for keyless OIDC
   - `port`: application container port (default `8080`)
   - Optional: `branch` (`main`), `enable_waf` (`true`), VPC `subnet_ids` & `security_group_ids`

3. **Generate the stack and CI workflow:**
   ```bash
   python3 scripts/configure.py \
     --stack ecs-fargate-oidc \
     --project <project> \
     --region <region> \
     --github-repo <owner/repo> \
     --port <port> \
     --output ./generated/<project>
   ```

4. **Validate before applying:**
   - Check generated `terraform.tfvars` and `.github/workflows/deploy.yml`.
   - If `terraform` is installed, run `terraform -chdir=./generated/<project> fmt -check` and `terraform -chdir=./generated/<project> validate`.
   - Never commit static AWS access keys (`AWS_ACCESS_KEY_ID` / `AWS_SECRET_ACCESS_KEY`); always use the generated OIDC IAM role (`AWS_DEPLOY_ROLE_ARN`).

5. **Guide or run deployment (only with explicit user confirmation):**
   - `terraform init && terraform plan && terraform apply`
   - Set `AWS_DEPLOY_ROLE_ARN` in the target GitHub repo secrets (`gh secret set AWS_DEPLOY_ROLE_ARN`).

