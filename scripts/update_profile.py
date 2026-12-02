"""Update dynamic sections of PROFILE_README.md from notes/ and GitHub API."""

from __future__ import annotations

import argparse
import datetime as dt
from pathlib import Path

from github_client import fetch_user_repos, load_config
from publish_from_backlog import NOTES_DIR, extract_title, parse_frontmatter

ROOT = Path(__file__).resolve().parent.parent
PROFILE_PATH = ROOT / "PROFILE_README.md"


def replace_section(content: str, marker: str, replacement: str) -> str:
    """Replace text between <!-- MARKER:START --> and <!-- MARKER:END -->."""
    start_tag = f"<!-- {marker}:START -->"
    end_tag = f"<!-- {marker}:END -->"
    start_idx = content.find(start_tag)
    end_idx = content.find(end_tag)
    if start_idx == -1 or end_idx == -1 or end_idx < start_idx:
        return content
    before = content[: start_idx + len(start_tag)]
    after = content[end_idx:]
    return f"{before}\n{replacement.strip()}\n{after}"


def build_notes_block(
    notes_dir: Path = NOTES_DIR,
    limit: int = 5,
    notes_repo: str = "Sohail-9/cloudcraft-runbooks",
) -> str:
    """Format the latest published Cloud & DevOps notes as Markdown bullets."""
    items: list[tuple[str, str, str]] = []
    for path in sorted(notes_dir.rglob("*.md")):
        if path.name == "INDEX.md":
            continue
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
        title = extract_title(meta, body, path.stem)
        published = meta.get("published", "")
        rel = path.relative_to(ROOT).as_posix()
        items.append((published, title, rel))

    if not items:
        return "_No published runbooks yet. Run `python3 scripts/publish_from_backlog.py` to publish the first note._"

    items.sort(key=lambda x: (x[0], x[2]), reverse=True)
    lines = []
    for published, title, rel in items[:limit]:
        prefix = f"`{published}` — " if published else ""
        url = f"https://github.com/{notes_repo}/blob/main/{rel}"
        lines.append(f"- {prefix}[{title}]({url})")
    return "\n".join(lines)


def build_portfolio_block(username: str, keywords: list[str]) -> str:
    """Fetch public repos and summarize Cloud/DevOps portfolio highlights."""
    try:
        repos = fetch_user_repos(username, include_forks=False)
    except RuntimeError as exc:
        return f"_GitHub API unavailable ({exc}); snapshot skipped._"

    total_stars = sum(r.get("stargazers_count", 0) for r in repos)
    devops_repos = [
        r
        for r in repos
        if any(
            kw in " ".join([r["name"].lower(), (r.get("description") or "").lower(), " ".join(r.get("topics") or [])])
            for kw in keywords
        )
    ]
    today = dt.date.today().isoformat()
    lines = [
        f"- **Public Original Repositories:** {len(repos)} ({len(devops_repos)} Cloud/DevOps focused) · **Total Stars:** {total_stars}",
        f"- **Last Synced:** `{today}` via `cloudcraft-runbooks`",
    ]
    return "\n".join(lines)


def update_profile(username: str, profile_path: Path = PROFILE_PATH) -> None:
    """Refresh PROFILE_README.md dynamic sections in place."""
    config = load_config()
    text = profile_path.read_text(encoding="utf-8")
    notes_repo = config.get("notes_repo", f"{username}/cloudcraft-runbooks")
    notes_md = build_notes_block(notes_repo=notes_repo)
    portfolio_md = build_portfolio_block(username, config.get("devops_keywords", []))

    updated = replace_section(text, "NOTES", notes_md)
    updated = replace_section(updated, "PORTFOLIO", portfolio_md)
    profile_path.write_text(updated, encoding="utf-8")
    print(f"Updated {profile_path}")


def main() -> None:
    config = load_config()
    parser = argparse.ArgumentParser(description="Update PROFILE_README.md dynamic sections.")
    parser.add_argument("--username", default=config["username"], help="GitHub username.")
    parser.add_argument("--profile", type=Path, default=PROFILE_PATH, help="Path to PROFILE_README.md.")
    args = parser.parse_args()
    update_profile(args.username, args.profile)


if __name__ == "__main__":
    main()

