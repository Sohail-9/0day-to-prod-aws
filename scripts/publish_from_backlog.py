"""Publish the next queued Cloud/DevOps runbook from backlog/ into notes/."""

from __future__ import annotations

import argparse
import datetime as dt
import os
import random
import re
import shutil
from pathlib import Path

from github_client import load_config

ROOT = Path(__file__).resolve().parent.parent
BACKLOG_DIR = ROOT / "backlog"
NOTES_DIR = ROOT / "notes"
INDEX_PATH = NOTES_DIR / "INDEX.md"


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    """Extract simple YAML-style key: value frontmatter if present."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text

    meta: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip().lower()] = value.strip().strip('"').strip("'")
    return meta, text[end + 5 :]


def extract_title(meta: dict[str, str], body: str, fallback: str) -> str:
    """Resolve a human-readable title from frontmatter or first Markdown heading."""
    if meta.get("title"):
        return meta["title"]
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback.replace("-", " ").title()


def slugify_category(category: str) -> str:
    """Normalize category name into a safe directory name."""
    cleaned = re.sub(r"[^a-z0-9-]+", "-", category.lower()).strip("-")
    return cleaned or "general"


def rebuild_index(notes_dir: Path = NOTES_DIR, index_path: Path = INDEX_PATH) -> list[dict[str, str]]:
    """Rebuild notes/INDEX.md from all published markdown notes."""
    entries: list[dict[str, str]] = []
    for path in sorted(notes_dir.rglob("*.md")):
        if path == index_path:
            continue
        raw = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(raw)
        rel = path.relative_to(notes_dir).as_posix()
        entries.append(
            {
                "title": extract_title(meta, body, path.stem),
                "category": meta.get("category", path.parent.name if path.parent != notes_dir else "general"),
                "published": meta.get("published", ""),
                "rel_path": rel,
            }
        )

    entries.sort(key=lambda e: (e["published"], e["rel_path"]), reverse=True)
    lines = [
        "# Cloud & DevOps Engineering Notes",
        "",
        "Curated production runbooks, IaC patterns, and DevSecOps checklists.",
        "",
        "| Published | Category | Note |",
        "| :--- | :--- | :--- |",
    ]
    for item in entries:
        pub = item["published"] or "—"
        lines.append(f"| {pub} | `{item['category']}` | [{item['title']}]({item['rel_path']}) |")

    index_path.parent.mkdir(parents=True, exist_ok=True)
    index_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return entries


def publish_next(
    *,
    backlog_dir: Path = BACKLOG_DIR,
    notes_dir: Path = NOTES_DIR,
    dry_run: bool = False,
    natural_jitter: bool = False,
    skip_probability: float = 0.15,
    today: str | None = None,
) -> Path | None:
    """Promote the next backlog markdown file into notes/<category>/."""
    if natural_jitter and random.random() < skip_probability:
        print(f"Natural cadence skip triggered (p={skip_probability:.2f}); no note published today.")
        return None

    candidates = sorted(p for p in backlog_dir.glob("*.md") if p.is_file())
    if not candidates:
        print("Backlog is empty; nothing to publish.")
        return None

    source = candidates[0]
    raw = source.read_text(encoding="utf-8")
    meta, body = parse_frontmatter(raw)
    category = slugify_category(meta.get("category", "devops"))
    title = extract_title(meta, body, source.stem)
    pub_date = today or dt.date.today().isoformat()

    # Strip numeric prefix like 001- when moving to notes/
    clean_name = re.sub(r"^\d+-", "", source.name)
    dest_dir = notes_dir / category
    dest = dest_dir / clean_name

    if dry_run:
        print(f"[DRY RUN] Would publish '{title}' -> {dest.relative_to(ROOT.parent if ROOT.parent in dest.parents else dest.parent)}")
        return dest

    dest_dir.mkdir(parents=True, exist_ok=True)
    stamped_meta = dict(meta)
    stamped_meta["title"] = title
    stamped_meta["category"] = category
    stamped_meta["published"] = pub_date

    frontmatter_lines = ["---"] + [f"{k}: {v}" for k, v in stamped_meta.items()] + ["---", ""]
    dest.write_text("\n".join(frontmatter_lines) + body.lstrip("\n"), encoding="utf-8")
    shutil.move(str(source), str(dest)) if False else source.unlink()

    rebuild_index(notes_dir=notes_dir, index_path=notes_dir / "INDEX.md")

    commit_msg = f"docs({category}): add {title.lower()}"
    print(f"Published: {dest}")
    print(f"Suggested commit: {commit_msg}")

    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        with open(github_output, "a", encoding="utf-8") as fh:
            fh.write(f"published=true\ncommit_message={commit_msg}\n")
    return dest


def main() -> None:
    config = load_config()
    parser = argparse.ArgumentParser(description="Publish next queued Cloud/DevOps note.")
    parser.add_argument("--dry-run", action="store_true", help="Preview without modifying files.")
    parser.add_argument(
        "--natural-jitter",
        action="store_true",
        help="Probabilistically skip a day to maintain a natural commit cadence.",
    )
    args = parser.parse_args()

    publish_next(
        dry_run=args.dry_run,
        natural_jitter=args.natural_jitter,
        skip_probability=float(config.get("skip_probability", 0.15)),
    )


if __name__ == "__main__":
    main()

