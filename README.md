# cloudcraft-runbooks

Automated **Cloud & DevOps Portfolio Operations** repository for [@Sohail-9](https://github.com/Sohail-9).

This repository maintains:
1. **Drip-published Cloud & DevOps Engineering Notes** (`backlog/` -> `notes/`): Real, production-grounded runbooks, Terraform patterns, EKS/ECS checklists, and DevSecOps CI templates published on a natural cadence.
2. **GitHub Profile `README.md` Generator** (`PROFILE_README.md`): Keeps profile highlights, core stack, latest published runbooks, and top repository metrics up to date—with optional sync to `Sohail-9/Sohail-9`.
3. **Repository Hygiene & Pin Auditor** (`scripts/audit_repos.py` -> `reports/repo_audit.md`): Scores public repositories for Cloud/DevOps portfolio readiness, flags missing descriptions/topics, and recommends the top 6 repositories to pin.

> [!NOTE]
> GitHub's public REST and GraphQL APIs do not expose a mutation to pin/unpin repositories programmatically. Use `reports/repo_audit.md` to review your top 6 recommended pins and update them in the GitHub UI under **Customize your pins**.

## Repository Layout

```text
.
├── .github/workflows/
│   ├── ci.yml                # Unit tests & script validation
│   └── portfolio-ops.yml     # Scheduled backlog publisher, profile updater & repo auditor
├── backlog/                  # Queued Cloud/DevOps runbooks waiting to be published
├── config/
│   └── profile.json          # Profile, jitter, and scoring configuration
├── notes/                    # Published engineering notes & INDEX.md
├── reports/                  # Generated repo hygiene & pin-readiness report
├── scripts/
│   ├── audit_repos.py        # Audits public repos & recommends top 6 pins
│   ├── github_client.py      # Zero-dependency GitHub REST API client
│   ├── publish_from_backlog.py
│   └── update_profile.py     # Updates PROFILE_README.md dynamic sections
├── tests/
│   └── test_ops.py           # Unit tests
└── PROFILE_README.md         # Flagship GitHub Profile README for Sohail-9
```

## Quick Start (Local)

```bash
# 1. Run unit tests
python3 -m unittest discover -s tests -v

# 2. Preview publishing the next backlog note (dry run)
python3 scripts/publish_from_backlog.py --dry-run

# 3. Audit public repositories for Sohail-9 and generate reports/repo_audit.md
python3 scripts/audit_repos.py --username Sohail-9

# 4. Refresh PROFILE_README.md with latest notes and repo stats
python3 scripts/update_profile.py --username Sohail-9
```

## GitHub Actions Setup

1. Push this repository to GitHub (e.g., `Sohail-9/cloudcraft-runbooks`).
2. Ensure **Workflow permissions** are set to **Read and write permissions** (`Settings -> Actions -> General`).
3. *(Optional)* To automatically sync `PROFILE_README.md` into your `Sohail-9/Sohail-9` profile repository:
   - Create a fine-grained Personal Access Token (PAT) with `Contents: Read and write` on `Sohail-9/Sohail-9`.
   - Add it as a repository secret named `PROFILE_SYNC_TOKEN`.
4. Trigger **Portfolio Ops** manually once from the **Actions** tab (`workflow_dispatch`) to verify everything end-to-end.

