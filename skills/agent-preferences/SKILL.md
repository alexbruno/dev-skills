---
name: agent-preferences
description: >-
  Capture standing user engineering, style, and workflow preferences so the
  user never has to repeat the same instruction across sessions. Use when the
  user states a durable rule (e.g., "never use em-dashes", "always use pnpm",
  "prefer early returns") during project work. Do not use for one-off task
  instructions, recurring agent bug classes (use `error-to-guardrail`), or
  architectural trade-offs (use `decision-records`).
---

# Agent Preferences

Persist durable user and team preferences into versioned agent instructions so
the user never has to repeat the same correction or working rule twice.

## When to Use / When Not to Use

- **Use when**: the user states a standing preference, writing/formatting rule,
  coding convention, tool choice, or interaction habit meant to apply across
  future tasks (e.g., "never use em-dashes in text; use commas instead",
  "always use `pnpm`", "prefer early returns over nested `if`s").
- **Do not use for**:
  - One-off instructions scoped only to the current turn or file.
  - Recurring agent error classes that should be caught by tests, linters, or
    CI first — use `error-to-guardrail`.
  - Hard-to-reverse architectural or technical trade-offs — use
    `decision-records`.

## Core Rules

1. **Storage (`AGENTS.md` first, optional `docs/conventions.md` overflow)**:
   - Record concise, actionable preferences under a `## Agent Preferences`
     section in the repository's `AGENTS.md` (or the repository's existing
     agent instructions file if one is already established). Create `AGENTS.md`
     at the repo root if none exists.
   - Keep `AGENTS.md` lean. If the preference list grows large or requires
     extended examples/rationale, move the full catalog to `docs/conventions.md`
     and keep a short pointer in `AGENTS.md` so agents still load it.
   - **Never** mix standing preferences into ADRs (`docs/decisions/`) and
     **never** reference unversioned `workflow/` paths or local backlog/task
     IDs (when traceability is helpful, link only durable external tracker
     tickets via MCP/API/CLI or user links, per `spec-driven-workflow`).
2. **Autonomy vs. Confirmation**:
   - **Explicit permanent intent** (clear cues such as "never…", "always…",
     "from now on…", "stop doing…", "in this project, remember to…"): record
     the rule directly and report the exact line and file updated.
   - **Ambiguous intent** (could be a one-off adjustment for the current task):
     confirm briefly with the user before editing any versioned file.
3. **Concise, Testable, Deduplicated Rules**:
   - Read existing rules before writing; update or replace conflicting entries
     instead of appending duplicates or contradictions.
   - Write each preference as a single imperative bullet stating both what to
     do (or avoid) and the preferred alternative when applicable.
   - Never store secrets, credentials, personal tokens, or machine-specific
     absolute paths.

## Workflow

1. **Classify the instruction**: verify it is a durable preference (not a
   one-off tweak, a bug-class guardrail for `error-to-guardrail`, or an ADR for
   `decision-records`).
2. **Check intent clarity**: proceed directly if permanent intent is explicit;
   otherwise ask briefly whether the user wants it saved permanently.
3. **Inspect existing rules**: read `AGENTS.md` (and `docs/conventions.md`, if
   present) to avoid duplicates or conflicts.
4. **Record the preference**: add or refine a concise imperative bullet under
   `## Agent Preferences` in `AGENTS.md` (using `docs/conventions.md` only
   for overflow, linked from `AGENTS.md`).
5. **Apply immediately & report**: apply the preference to the current task
   right away and show the user the exact rule and file path updated.

## Output / Verification

- **Done when**:
  - The preference is recorded as a single, clear, non-duplicative rule in
    `AGENTS.md` (or linked `docs/conventions.md`).
  - No secrets, local paths, or unversioned `workflow/` references were added.
  - The preference is already respected in the current output/task and the user
    is told what was written.

## Guardrails / Anti-Patterns

- **Over-recording**: saving one-off instructions as permanent project rules.
- **Wrong artifact**: placing preferences inside `docs/decisions/` (ADRs) or
  linking them to unversioned `workflow/` files.
- **Rule drift**: appending new bullets without checking for duplicates or
  contradictions.
- **Context bloat**: turning `AGENTS.md` into long prose instead of crisp
  bullets (move extended guidance to `docs/conventions.md`).
- **Replacing deterministic checks**: using a prose preference when a linter,
  formatter, or test should enforce a recurring error class
  (`error-to-guardrail`).

## References

- `error-to-guardrail` — recurring agent error classes (automated checks first).
- `decision-records` — hard-to-reverse architectural trade-offs
  (`docs/decisions/`).
- `docs/skill-authoring.md` — repository skill structure and trigger standards.
