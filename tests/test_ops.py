"""Unit tests for github-devops-ops scripts."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from audit_repos import generate_audit_report, score_repo  # noqa: E402
from publish_from_backlog import parse_frontmatter, publish_next  # noqa: E402
from update_profile import replace_section  # noqa: E402


class TestBacklogPublisher(unittest.TestCase):
    def test_parse_frontmatter_and_publish(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            backlog = tmp_path / "backlog"
            notes = tmp_path / "notes"
            backlog.mkdir()

            sample = backlog / "001-eks-test.md"
            sample.write_text(
                "---\ntitle: EKS Test Runbook\ncategory: kubernetes\n---\n\n# EKS Test\nBody.\n",
                encoding="utf-8",
            )

            dest = publish_next(backlog_dir=backlog, notes_dir=notes, today="2026-12-03")
            self.assertIsNotNone(dest)
            assert dest is not None
            self.assertTrue(dest.exists())
            self.assertFalse(sample.exists())
            self.assertEqual(dest.name, "eks-test.md")
            self.assertEqual(dest.parent.name, "kubernetes")

            meta, body = parse_frontmatter(dest.read_text(encoding="utf-8"))
            self.assertEqual(meta["published"], "2026-12-03")
            self.assertIn("# EKS Test", body)
            self.assertTrue((notes / "INDEX.md").exists())


class TestRepoAuditor(unittest.TestCase):
    def test_score_repo_and_report(self) -> None:
        keywords = ["aws", "terraform", "eks", "devops"]
        strong_repo = {
            "name": "aws-eks-terraform",
            "html_url": "https://github.com/Sohail-9/aws-eks-terraform",
            "description": "Modular Terraform for production AWS EKS clusters.",
            "topics": ["aws", "eks", "terraform", "devops"],
            "fork": False,
            "license": {"spdx_id": "MIT"},
            "stargazers_count": 3,
            "language": "HCL",
            "pushed_at": "2026-11-01T00:00:00Z",
        }
        weak_repo = {
            "name": "random-fork",
            "html_url": "https://github.com/Sohail-9/random-fork",
            "description": None,
            "topics": [],
            "fork": True,
            "license": None,
            "stargazers_count": 0,
            "language": None,
            "pushed_at": "2025-01-01T00:00:00Z",
        }
        strong_score, strong_gaps = score_repo(strong_repo, keywords)
        weak_score, weak_gaps = score_repo(weak_repo, keywords)

        self.assertEqual(strong_score, 100)
        self.assertEqual(strong_gaps, [])
        self.assertLess(weak_score, 30)
        self.assertIn("missing description", weak_gaps)

        report = generate_audit_report("Sohail-9", [weak_repo, strong_repo], keywords, pin_count=6)
        self.assertIn("aws-eks-terraform", report)
        self.assertIn("Ready to pin", report)


class TestProfileUpdater(unittest.TestCase):
    def test_replace_section(self) -> None:
        doc = "Header\n<!-- NOTES:START -->\nold\n<!-- NOTES:END -->\nFooter\n"
        updated = replace_section(doc, "NOTES", "- new note")
        self.assertIn("- new note", updated)
        self.assertNotIn("\nold\n", updated)


if __name__ == "__main__":
    unittest.main()
