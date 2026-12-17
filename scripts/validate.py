#!/usr/bin/env python3
"""Deterministic local validator for dev-skills (docs/skill-authoring.md §9)."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT.joinpath("skills")
README_PATH = ROOT.joinpath("README.md")
CHANGELOG_PATH = ROOT.joinpath("CHANGELOG.md")
DOCS_DIR = ROOT.joinpath("docs")
AGENTS_PATH = ROOT.joinpath("AGENTS.md")

TARGET_MAX_LINES = 150
HARD_MAX_LINES = 250
MAX_DESCRIPTION_CHARS = 600

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
SECRET_PATTERNS = [
    ("GitHub token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b")),
    ("GitLab personal access token", re.compile(r"\bglpat-[A-Za-z0-9\-_]{20,}\b")),
    ("AWS access key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("Google / Gemini / GCP API key", re.compile(r"\bAIza[0-9A-Za-z\-_]{35}\b")),
    ("Google OAuth access token", re.compile(r"\bya29\.[0-9A-Za-z\-_]{20,}\b")),
    ("GCP service account JSON", re.compile(r'"type"\s*:\s*"service_account"')),
    ("Azure storage connection string", re.compile(r"DefaultEndpointsProtocol=https;AccountName=[^;]+;AccountKey=[^;\s]+")),
    ("Azure SAS signature", re.compile(r"\b(?:sv=\d{4}-\d{2}-\d{2}&[^ \n]*sig=[A-Za-z0-9%+/=]{20,})")),
    ("Anthropic / Claude API key", re.compile(r"\bsk-ant-[A-Za-z0-9\-_]{20,}\b")),
    ("OpenAI API key", re.compile(r"\bsk-(?:proj-|svcacct-)?[A-Za-z0-9\-_]{20,}\b")),
    ("Hugging Face token", re.compile(r"\bhf_[A-Za-z0-9]{20,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
    ("Stripe API key", re.compile(r"\b(?:sk|rk)_(?:live|test)_[0-9A-Za-z]{20,}\b")),
    ("Linear API key", re.compile(r"\blin_api_[A-Za-z0-9]{20,}\b")),
    ("npm access token", re.compile(r"\bnpm_[A-Za-z0-9]{30,}\b")),
    ("PyPI API token", re.compile(r"\bpypi-AgEI[A-Za-z0-9\-_]{30,}\b")),
    ("Private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
]
LOCAL_PATH_PATTERNS = [
    ("Linux home path", re.compile(r"/home/[a-zA-Z0-9._-]+/")),
    ("macOS home path", re.compile(r"/Users/[a-zA-Z0-9._-]+/")),
    ("Windows user path", re.compile(r"[A-Za-z]:\\Users\\")),
]
BACKLOG_ID_RE = re.compile(r"\b(?:B-?\d+[a-z]?|M-?\d+)\b")
TEMPLATE_FILES_ALLOWED_IDS = {
    "skills/spec-driven-workflow/resources/BACKLOG.md",
    "skills/spec-driven-workflow/resources/VALIDATION.md",
}


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, text

    data: dict[str, str] = {}
    current_key: str | None = None
    current_vals: list[str] = []
    for line in lines[1:end_idx]:
        match = re.match(r"^([a-zA-Z0-9_-]+):\s*(.*)$", line)
        if match and not line.startswith(" "):
            if current_key is not None:
                data[current_key] = " ".join(current_vals).strip()
            current_key = match.group(1)
            val = match.group(2).strip()
            current_vals = [] if val in {">-", ">", "|", "|-"} else [val]
        elif current_key is not None and line.startswith(" "):
            current_vals.append(line.strip())
    if current_key is not None:
        data[current_key] = " ".join(current_vals).strip()

    body = "\n".join(lines[end_idx + 1 :])
    return data, body


def strip_fenced_code(text: str) -> str:
    out: list[str] = []
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if not in_code:
            out.append(line)
    return "\n".join(out)


def check_relative_links(md_path: Path, errors: list[str]) -> None:
    text = strip_fenced_code(md_path.read_text(encoding="utf-8"))
    try:
        rel_file = md_path.relative_to(ROOT).as_posix()
    except ValueError:
        rel_file = md_path.as_posix()
    for raw_target in LINK_RE.findall(text):
        target = raw_target.strip().split()[0]
        if (
            not target
            or target.startswith(("http://", "https://", "mailto:", "#"))
            or any(token in target for token in ("<", ">", "XXXX-", "AUDIT-", "./assets/", "../BACKLOG.md"))
        ):
            continue
        path_part = target.split("#", 1)[0]
        if not path_part:
            continue
        resolved = (md_path.parent / path_part).resolve()
        if not resolved.exists():
            errors.append(f"{rel_file}: broken relative link '{raw_target}'")


def check_hygiene(md_path: Path, errors: list[str]) -> None:
    text = md_path.read_text(encoding="utf-8")
    try:
        rel_file = md_path.relative_to(ROOT).as_posix()
    except ValueError:
        rel_file = md_path.as_posix()
    for label, pattern in SECRET_PATTERNS:
        if pattern.search(text):
            errors.append(f"{rel_file}: potential secret detected ({label})")
    for label, pattern in LOCAL_PATH_PATTERNS:
        if pattern.search(text):
            errors.append(f"{rel_file}: machine-specific local path detected ({label})")
    if rel_file not in TEMPLATE_FILES_ALLOWED_IDS:
        body = strip_fenced_code(text)
        matches = sorted(set(BACKLOG_ID_RE.findall(body)))
        if matches:
            errors.append(f"{rel_file}: potential local backlog ID(s) found: {', '.join(matches)}")


def discover_skill_files() -> list[Path]:
    return sorted(
        p for p in SKILLS_DIR.glob("*/SKILL.md") if p.parent.name != "system"
    )


def validate_skills(errors: list[str], warnings: list[str]) -> list[str]:
    skill_files = discover_skill_files()
    skill_names: list[str] = []

    for skill_path in skill_files:
        dir_name = skill_path.parent.name
        skill_names.append(dir_name)
        rel_file = skill_path.relative_to(ROOT).as_posix()
        text = skill_path.read_text(encoding="utf-8")
        line_count = len(text.splitlines())

        fm, body = parse_frontmatter(text)
        if not fm:
            errors.append(f"{rel_file}: missing or malformed YAML frontmatter")
            continue

        if fm.get("name") != dir_name:
            errors.append(f"{rel_file}: frontmatter name '{fm.get('name')}' does not match directory '{dir_name}'")

        description = fm.get("description", "")
        if not description:
            errors.append(f"{rel_file}: missing frontmatter description")
        elif len(description) > MAX_DESCRIPTION_CHARS:
            errors.append(f"{rel_file}: description length {len(description)} exceeds {MAX_DESCRIPTION_CHARS} chars")

        if line_count > HARD_MAX_LINES:
            errors.append(f"{rel_file}: {line_count} lines exceeds hard cap of {HARD_MAX_LINES}")
        elif line_count > TARGET_MAX_LINES:
            warnings.append(f"{rel_file}: {line_count} lines exceeds target of {TARGET_MAX_LINES} (under {HARD_MAX_LINES} cap)")

        has_trigger = bool(
            re.search(r"(?i)\buse\s+(this\s+skill\s+)?(when|after|for)\b", description)
            or re.search(r"(?im)^#{2,3}\s+when\s+to\s+(use|apply|create|suggest)", body)
            or re.search(r"(?im)^#{2,3}\s+when\s+asked\b", body)
        )
        if not has_trigger:
            warnings.append(f"{rel_file}: no explicit 'Use when' clause or 'When to Use/Apply/Create' heading")

        has_verification = bool(
            re.search(r"(?im)^##\s+.*(verif|output|done|checklist|guardrail|rules|maintenance|sign-off)", body)
        )
        if not has_verification:
            warnings.append(f"{rel_file}: no verification/output/done section heading found")

    return skill_names


def validate_readme(skill_names: list[str], errors: list[str]) -> None:
    text = README_PATH.read_text(encoding="utf-8")
    match = re.search(r"##\s+Available Skills\s+\((\d+)\)", text)
    if not match:
        errors.append("README.md: missing '## Available Skills (N)' heading")
    else:
        documented = int(match.group(1))
        if documented != len(skill_names):
            errors.append(f"README.md: documents {documented} skills, but found {len(skill_names)} in skills/*/SKILL.md")

    for name in skill_names:
        expected_link = f"./skills/{name}/SKILL.md"
        if expected_link not in text:
            errors.append(f"README.md: missing catalog link '{expected_link}'")


def run_snyk_inspect(expected_count: int, errors: list[str]) -> None:
    cmd = ["uvx", "snyk-agent-scan@latest", "inspect", "./skills/"]
    try:
        result = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
    except FileNotFoundError:
        errors.append("uvx not found on PATH; install uv (https://docs.astral.sh/uv/) or run without --snyk-inspect")
        return
    if result.returncode != 0:
        errors.append(f"snyk-agent-scan inspect failed (exit {result.returncode}): {result.stderr.strip() or result.stdout.strip()}")
        return
    combined = f"{result.stdout}\n{result.stderr}"
    match = re.search(r"found\s+(\d+)\s+skills", combined)
    if not match:
        errors.append("snyk-agent-scan inspect output did not report discovered skill count")
    elif int(match.group(1)) != expected_count:
        errors.append(f"snyk-agent-scan inspect found {match.group(1)} skills, expected {expected_count}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate dev-skills repository structure and hygiene.")
    parser.add_argument(
        "--snyk-inspect",
        action="store_true",
        help="Also run local 'uvx snyk-agent-scan@latest inspect ./skills/' (no SNYK_TOKEN required).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat authoring warnings as validation failures.",
    )
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    skill_names = validate_skills(errors, warnings)
    validate_readme(skill_names, errors)

    root_docs = [README_PATH, AGENTS_PATH]
    if CHANGELOG_PATH.exists():
        root_docs.append(CHANGELOG_PATH)
    else:
        errors.append("CHANGELOG.md: missing root changelog")

    md_files = sorted(
        [p for p in SKILLS_DIR.rglob("*.md") if "system" not in p.relative_to(SKILLS_DIR).parts]
        + list(DOCS_DIR.rglob("*.md"))
        + root_docs
    )
    for md_path in md_files:
        check_relative_links(md_path, errors)
        check_hygiene(md_path, errors)

    if args.snyk_inspect:
        run_snyk_inspect(len(skill_names), errors)

    print(f"Validated {len(skill_names)} skills and {len(md_files)} Markdown files.")
    for warning in warnings:
        print(f"WARN: {warning}")
    for error in errors:
        print(f"ERROR: {error}")

    if errors:
        print(f"\nFAILED with {len(errors)} error(s) and {len(warnings)} warning(s).")
        return 1
    if args.strict and warnings:
        print(f"\nFAILED in strict mode with {len(warnings)} warning(s).")
        return 1

    print(f"\nPASSED with 0 errors and {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
