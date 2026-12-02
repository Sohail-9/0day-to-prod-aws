"""Minimal zero-dependency GitHub REST API client."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

API_BASE = "https://api.github.com"


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    """Load profile configuration from config/profile.json."""
    path = config_path or Path(__file__).resolve().parent.parent / "config" / "profile.json"
    return json.loads(path.read_text(encoding="utf-8"))


def get_token() -> str | None:
    """Return a GitHub token from environment variables if available."""
    return os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")


def github_request(
    path: str,
    *,
    method: str = "GET",
    payload: dict[str, Any] | None = None,
    token: str | None = None,
) -> Any:
    """Perform a JSON request against the GitHub REST API."""
    url = path if path.startswith("https://") else f"{API_BASE}{path}"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "cloudcraft-runbooks/1.0",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    auth_token = token or get_token()
    if auth_token:
        headers["Authorization"] = f"Bearer {auth_token}"

    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    if data is not None:
        headers["Content-Type"] = "application/json"

    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = resp.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"GitHub API {method} {url} failed ({exc.code}): {body}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"GitHub API {method} {url} network error: {exc.reason}") from exc


def fetch_user_repos(username: str, *, include_forks: bool = True) -> list[dict[str, Any]]:
    """Fetch all public repositories for a GitHub user via pagination."""
    repos: list[dict[str, Any]] = []
    page = 1
    while True:
        batch = github_request(
            f"/users/{username}/repos?per_page=100&sort=updated&page={page}"
        )
        if not isinstance(batch, list) or not batch:
            break
        for repo in batch:
            if include_forks or not repo.get("fork"):
                repos.append(repo)
        if len(batch) < 100:
            break
        page += 1
    return repos

