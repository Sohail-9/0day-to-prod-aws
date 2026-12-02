"""Audit public GitHub repositories for Cloud/DevOps portfolio readiness."""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
from typing import Any

from github_client import fetch_user_repos, github_request, load_config

ROOT = Path(__file__).resolve().parent.parent
REPORT_PATH = ROOT / "reports" / "repo_audit.md"


def score_repo(repo: dict[str, Any], keywords: list[str]) -> tuple[int, list[str]]:
    """Score a repository (0-100) for Cloud/DevOps showcase quality."""
    score = 0
    gaps: list[str] = []

    name = (repo.get("name") or "").lower()
    desc = (repo.get("description") or "").strip()
    topics = [t.lower() for t in (repo.get("topics") or [])]
    is_fork = bool(repo.get("fork"))

    if not is_fork:
        score += 25
    else:
        gaps.append("forked repo (prefer original projects for pins)")

    if desc:
        score += 20
        if len(desc) < 25:
            gaps.append("short description")
    else:
        gaps.append("missing description")

    if topics:
        score += 20
    else:
        gaps.append("missing topics")

    if repo.get("license"):
        score += 10
    else:
        gaps.append("missing license")

    haystack = " ".join([name, desc.lower(), " ".join(topics)])
    matched = [kw for kw in keywords if kw in haystack]
    if matched:
        score += min(20, 5 * len(matched))
    else:
        gaps.append("no Cloud/DevOps keywords in name/description/topics")

    if repo.get("stargazers_count", 0) > 0:
        score += 5

    return min(score, 100), gaps


def generate_audit_report(
    username: str,
    repos: list[dict[str, Any]],
    keywords: list[str],
    pin_count: int = 6,
) -> str:
    """Build a Markdown audit report with top pin recommendations and cleanup actions."""
    scored: list[tuple[int, dict[str, Any], list[str]]] = []
    for repo in repos:
        if repo.get("archived"):
            continue
        score, gaps = score_repo(repo, keywords)
        scored.append((score, repo, gaps))

    scored.sort(key=lambda item: (item[0], item[1].get("stargazers_count", 0), item[1].get("pushed_at", "")), reverse=True)

    today = dt.date.today().isoformat()
    lines = [
        f"# GitHub Portfolio Audit for @{username}",
        "",
        f"_Generated on {today} across {len(scored)} active public repositories._",
        "",
        f"## Top {pin_count} Recommended Pinned Repositories",
        "",
        "> GitHub's public API does not support pinning programmatically. Review this shortlist and set your pins via **Profile -> Customize your pins**.",
        "",
        "| Rank | Repository | Score | Language | Stars | Actionable Gaps |",
        "| :--- | :--- | :--- | :--- | :--- | :--- |",
    ]

    for idx, (score, repo, gaps) in enumerate(scored[:pin_count], start=1):
        name = repo["name"]
        url = repo["html_url"]
        lang = repo.get("language") or "—"
        stars = repo.get("stargazers_count", 0)
        gap_text = ", ".join(gaps) if gaps else "Ready to pin"
        lines.append(f"| {idx} | [{name}]({url}) | **{score}/100** | {lang} | {stars} | {gap_text} |")

    needs_cleanup = [(score, repo, gaps) for score, repo, gaps in scored if gaps]
    lines.extend([
        "",
        "## Repository Hygiene Backlog",
        "",
        f"Repositories with missing metadata or low Cloud/DevOps signal ({len(needs_cleanup)} total):",
        "",
        "| Repository | Score | Fork | Gaps |",
        "| :--- | :--- | :--- | :--- |",
    ])
    for score, repo, gaps in needs_cleanup[:20]:
        fork_label = "Yes" if repo.get("fork") else "No"
        lines.append(f"| [{repo['name']}]({repo['html_url']}) | {score}/100 | {fork_label} | {', '.join(gaps)} |")

    return "\n".join(lines) + "\n"


def apply_metadata(username: str, metadata_path: Path) -> None:
    """Apply declarative descriptions and topics from a JSON mapping."""
    mapping = json.loads(metadata_path.read_text(encoding="utf-8"))
    for repo_name, meta in mapping.items():
        if "description" in meta:
            github_request(
                f"/repos/{username}/{repo_name}",
                method="PATCH",
                payload={"description": meta["description"]},
            )
        if "topics" in meta:
            github_request(
                f"/repos/{username}/{repo_name}/topics",
                method="PUT",
                payload={"names": meta["topics"]},
            )
        print(f"Updated metadata for {username}/{repo_name}")


def main() -> None:
    config = load_config()
    parser = argparse.ArgumentParser(description="Audit GitHub repos for Cloud/DevOps portfolio readiness.")
    parser.add_argument("--username", default=config["username"], help="GitHub username to audit.")
    parser.add_argument("--output", type=Path, default=REPORT_PATH, help="Output Markdown report path.")
    parser.add_argument("--apply-metadata", type=Path, help="Optional JSON file with repo descriptions/topics to apply.")
    args = parser.parse_args()

    if args.apply_metadata:
        apply_metadata(args.username, args.apply_metadata)

    try:
        repos = fetch_user_repos(args.username)
    except RuntimeError as exc:
        print(f"Warning: {exc}")
        return

    report = generate_audit_report(
        args.username,
        repos,
        keywords=config.get("devops_keywords", []),
        pin_count=int(config.get("pin_count", 6)),
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(report, encoding="utf-8")
    print(f"Wrote audit report to {args.output}")


if __name__ == "__main__":
    main()

