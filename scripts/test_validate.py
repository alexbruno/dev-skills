#!/usr/bin/env python3
"""Focused tests for deterministic skill validation helpers."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

import validate


class FrontmatterTests(unittest.TestCase):
    def test_parse_frontmatter_returns_name_and_description(self) -> None:
        text = """---
name: example-skill
description: >-
  Do one focused job.
  Use when a focused example is needed.
---

# Example
"""

        frontmatter, body = validate.parse_frontmatter(text)

        self.assertEqual(frontmatter["name"], "example-skill")
        self.assertIn("Use when", frontmatter["description"])
        self.assertIn("# Example", body)


class LinkTests(unittest.TestCase):
    def test_reports_broken_relative_link(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "SKILL.md"
            md_path.write_text("[Missing](./missing.md)\n", encoding="utf-8")
            errors: list[str] = []

            validate.check_relative_links(md_path, errors)

            self.assertEqual(len(errors), 1)
            self.assertIn("broken relative link", errors[0])

    def test_ignores_external_and_fragment_links(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "SKILL.md"
            md_path.write_text(
                "[Web](https://example.com)\n[Section](#details)\n",
                encoding="utf-8",
            )
            errors: list[str] = []

            validate.check_relative_links(md_path, errors)

            self.assertEqual(errors, [])


class HygieneTests(unittest.TestCase):
    def test_reports_potential_secret(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "SKILL.md"
            md_path.write_text("token = ghp_" + ("A" * 20) + "\n", encoding="utf-8")
            errors: list[str] = []

            validate.check_hygiene(md_path, errors)

            self.assertTrue(any("potential secret" in error for error in errors))

    def test_reports_machine_specific_local_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            md_path = Path(tmp) / "SKILL.md"
            md_path.write_text("/home/alice/project\n", encoding="utf-8")
            errors: list[str] = []

            validate.check_hygiene(md_path, errors)

            self.assertTrue(any("machine-specific local path" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
