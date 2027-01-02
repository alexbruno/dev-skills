# AGENTS.md

Instructions for coding agents working in **`dev-skills`** — a curated collection of modular agent skills authored in Markdown and installable via `npx skills add alexbruno/dev-skills`. Most skills are stack-agnostic software-engineering skills, organized with interface and design skills and dedicated stack-specific skills in three catalog layers.

## Repository Map

- `skills/<name>/SKILL.md` (and optional `skills/<name>/resources/`): canonical agent skills.
- `docs/skill-authoring.md`: mandatory standard for creating, editing, and verifying skills.
- `README.md`: public installation instructions, lifecycle diagram, and skill catalog (must stay in sync with `skills/*/SKILL.md`).
- `CHANGELOG.md`: Keep a Changelog / SemVer history of notable repository changes.
- `scripts/validate.py` & `scripts/test_validate.py`: deterministic validator and unit tests enforcing `docs/skill-authoring.md` §9.
- `workflow/`: local, unversioned working directory (self-ignored via `workflow/.gitignore`). Never stage or commit anything inside `workflow/`.

## Using This Repository's Skills (Dogfooding)

The skills in `skills/<name>/SKILL.md` are **not only documentation being edited — they are also active operational tools for working on `dev-skills` itself**. When a task matches a skill's trigger, read and follow that skill:

- **Context & discovery**: `codebase-indexing` (docs-only mode: Repomix only, CodeGraph `N/A`).
- **Planning & delivery**: `spec-driven-workflow` and `planning-and-task-breakdown` for multi-file or structural changes.
- **Knowledge capture**: `agent-preferences` (update `## Agent Preferences` below when the user states a standing rule), `decision-records` (ADRs in `docs/decisions/`), `domain-knowledge`, `operational-runbooks`, and `error-to-guardrail`.
- **Quality & verification**: `verification-and-testing`, `code-review`, and `software-audit` when reviewing or auditing the repository.

## Authoring & Editing Skills

1. **Read `docs/skill-authoring.md` first** before creating, splitting, or editing any skill or resource.
2. **One skill, one job**: keep responsibilities focused with concrete positive and negative triggers in the YAML frontmatter `description` (< 600 chars).
3. **Context-budget discipline**: target **≤ 150 lines** per `SKILL.md` (hard cap **250**). Move templates, long tables, and rulebooks into `skills/<name>/resources/` and reference them inline at the step that needs them.
4. **Reference, don't repeat**: define canonical concepts once (e.g., KISS-first doctrine in `code-simplification`, workflow lifecycle in `spec-driven-workflow`) and point to them instead of duplicating prose.
5. **Keep `README.md` in sync**: whenever adding, renaming, or removing a skill, update the skill count (`Available Skills (N)`), the lifecycle diagram, and the corresponding catalog table in `README.md`.

## Version Control & Reference Hygiene

- **One-way references only**: never link to or reference unversioned `workflow/` paths or local backlog item IDs from any versioned file (skills, docs, ADRs, `README.md`, `AGENTS.md`, or commit messages). Local `workflow/` artifacts may point to versioned files, never the reverse.
- **No secrets or local paths**: never commit credentials, tokens, PII, or machine-specific absolute paths.
- **No auto-installs or host mutations**: never install third-party packages automatically or modify host/MCP configurations on the user's behalf; guide the user with official documentation when a required tool is missing.

## Codebase Indexing (Docs-Only Mode)

This repository is **docs-only** (Markdown files, no supported source code):

- **CodeGraph**: `N/A`. Skip CodeGraph entirely and do **not** create `.codegraph/`.
- **Repomix**: primary local context index at `repomix-output.md` (gitignored in `.gitignore`). Use it for fast cross-skill overview and pattern searches, and refresh it after significant skill additions, renames, or structural changes using the pre-installed `repomix` binary:
  ```bash
  repomix --style markdown -o repomix-output.md
  ```
  If `repomix` is not installed, do not install it or download via `npx` — explain the value of having it installed, point the user to `https://repomix.com/`, and fall back to plain file reads.

## Skill Validation (Local & CI)

All skills are validated locally and in CI (`.github/workflows/skill-validation.yml`) without requiring external API tokens or quotas (cloud Snyk security auditing is handled by `skills.sh` upon publication):

- **Validator tests & strict checks**: run `python3 scripts/test_validate.py` and `python3 scripts/validate.py --strict` to verify `docs/skill-authoring.md` §9 compliance (frontmatter, ≤ 150-line target, relative links, `README.md` skill count sync, and zero leaked secrets, local paths, or local backlog IDs).
- **Local Snyk parser check (optional, no `SNYK_TOKEN` required)**: when `uvx` is pre-installed, run `python3 scripts/validate.py --strict --snyk-inspect` (which executes `uvx snyk-agent-scan@latest inspect ./skills/`) to verify that Snyk's parser discovers all skills and resources cleanly. If `uvx` is missing, do **not** install it automatically; run `python3 scripts/validate.py --strict` without `--snyk-inspect` and share `https://docs.astral.sh/uv/` if the user wants it locally.

## Verification Checklist

Before claiming any skill or documentation change is complete, verify:

- [ ] `python3 scripts/test_validate.py` and `python3 scripts/validate.py --strict` pass with 0 errors and 0 warnings (use `--snyk-inspect` when `uvx` is available locally; CI always runs both via `.github/workflows/skill-validation.yml`).
- [ ] `repomix-output.md` is refreshed when significant skill or structure changes were made (and remains ignored by Git).

## Agent Preferences

- Write all repository files (skills, templates, docs, `README.md`, `AGENTS.md`) and commit messages in **English**.
- Use Conventional Commits (e.g., `feat(skills): ...`, `docs(readme): ...`, `refactor(skills): ...`, `chore: ...`) without local backlog IDs or `workflow/` references.
- When updating the `README.md` lifecycle diagram, keep `Plan & Discover` above `Build, Verify & Learn` and render both subgraphs left-to-right.
- Write Markdown prose (paragraphs, list items, blockquotes) as unwrapped single lines without hard column wrapping; preserve line breaks only for YAML frontmatter, code blocks, tables, and distinct metadata lines.
- Keep every skill fully generic and usable in any project: never reference any client, employer, project, product, or application the repository owner works on; named technologies, platforms, libraries, and public design systems may appear only as subject matter or clearly framed recommendations, and distilled source names appear only in `NOTICE` and the README credits section as licensing attribution.
- Keep the README usage-examples list exactly as it is: it is an introductory demonstration of the package, not a catalog. Do not add, remove, or rewrite examples when skills are added or changed, unless the owner explicitly asks.
