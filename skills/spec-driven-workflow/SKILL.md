---
name: spec-driven-workflow
description: >-
  Default software engineering workflow using `workflow/` with `BACKLOG.md`
  root and scoped `workflow/<slug>/` changes. Use when starting a non-trivial
  feature, fix, refactor, or architecture change in a `workflow/` repo. Do not
  use for typo-only edits, formatting, or trivial one-file fixes.
---

# Spec-Driven Workflow

Adopt this workflow for non-trivial changes. Use `workflow/` to separate value (`BACKLOG.md`), scope (`SPEC.md`), execution (`PLAN.md`), sharding (`TASKS.md`), review (`REVIEW.md`), and product validation (`VALIDATION.md`).

## Standard Operating Flow

Follow these phases in order:

0. **Discover & Frame (`BACKLOG.md`, conditional)** — Capture product intent, user value, priority, or a prioritized mini-backlog of evolutions/bugs (typically owned by the `product-owner` role) before technical specification.
1. **Specify (`SPEC.md`)** — Define the problem, scope, constraints, and acceptance criteria (consuming `BACKLOG.md` when present) before designing or coding.
2. **Plan (`PLAN.md`)** — Map the technical approach, affected files, ordered steps, and verification strategy.
3. **Shard (`TASKS.md`, conditional)** — Break the plan into trackable tasks only when complexity, multi-scope work, or parallel execution warrants it.
4. **Implement** — Execute against `PLAN.md` (or `TASKS.md`), keeping artifact statuses current as work progresses.
5. **Review (`REVIEW.md`)** — Record code review findings (human or agent) and resolve blockers/major issues before completion.
6. **Validate (`VALIDATION.md`, conditional)** — Hand the approved delivery back to the Product Owner (or stakeholder) with plain-language summary and validation scenarios to confirm product value before cleanup.

> **Trivial changes exception**: Skip `workflow/` artifacts only for trivial, self-contained edits (e.g., typo fixes, single-line formatting, or minor comment updates) where specification and planning add no value.

## Directory Layout

Keep **`workflow/BACKLOG.md` as the only process document at the `workflow/` root** (alongside the hidden `workflow/.gitignore` hygiene file). Always place all implementation-related artifacts (`SPEC.md`, `PLAN.md`, `TASKS.md`, `REVIEW.md`, `VALIDATION.md`, and change-specific assets) inside a dedicated subdirectory `workflow/<change-slug>/` named with a concise kebab-case slug identifying the feature, bug fix, refactor, or backlog item (e.g., `workflow/b1-checkout-fix/`, `workflow/user-authentication/`):

```text
workflow/
├── .gitignore
├── BACKLOG.md
├── audits/AUDIT-<YYYYMMDD>-<scope-slug>.md
├── assets/
└── <change-slug>/
    ├── assets/
    ├── SPEC.md
    ├── PLAN.md
    ├── TASKS.md
    ├── REVIEW.md
    └── VALIDATION.md
```

If `workflow/`, `workflow/<change-slug>/`, or any required artifact does not exist yet, **create the directory and initialize the missing files automatically** using the templates in `./resources/`. **Never place `SPEC.md`, `PLAN.md`, `TASKS.md`, `REVIEW.md`, or `VALIDATION.md` directly in `workflow/` root.** Keep `workflow/audits/` reports immutable; track live resolution in `workflow/BACKLOG.md` per `software-audit/resources/reconciliation.md`.

### Supporting Assets & Evidence

Any agent or contributor may attach screenshots, diagrams, logs, or other supporting files:

- **Storage location**: Store backlog evidence in `workflow/assets/` and change evidence in `workflow/<change-slug>/assets/` — never scatter temporary evidence files in the repository root, source directories, or tracked `docs/` folders.
- **Naming**: Use descriptive kebab-case filenames, optionally prefixed with an item or finding ID.
- **Linking**: Reference evidence with relative Markdown links or images.

### Version Control

The `workflow/` directory—including `workflow/.gitignore`, `workflow/assets/`, and all subdirectories—contains local process-management and guidance artifacts and **must never be tracked by Git**:

- When creating or initializing `workflow/`, ensure `workflow/.gitignore` exists and contains `*` (ignoring everything inside `workflow/`, including `workflow/.gitignore` itself). **Never modify the repository's root `.gitignore`.**
- Never stage or commit `workflow/` or any files inside it. If `workflow/` is somehow already tracked, warn the user before untrack/cleanup operations.
- **One-way references only (canonical rule)**: never write any reference to `workflow/` paths, local backlog item IDs, local task IDs, or local audit IDs inside any versioned repository file — including production code, comments, tests, docs, ADRs, changelogs, `AGENTS.md`, `README.md`, or commit messages. Local `workflow/` artifacts may point to versioned files, never the reverse. When traceability is helpful in versioned files or commits, reference only durable shared sources: commits, GitHub Issues/PRs, or tickets/cards from an external project-management system (e.g., Jira, Linear, Trello) accessed via MCP, API, CLI, or user-provided links.

## Artifact Lifecycle

### 0. `workflow/BACKLOG.md` — Capture Product Intent & Backlog (Conditional)

Create or update `BACKLOG.md` when a Product Owner (or stakeholder) wants to frame a new feature, improvement, or bug fix—or maintain a prioritized mini-backlog of software evolutions—before engineering specification begins.

- **Purpose**: Separate product discovery, priority, and user value (*why* and *who*) from technical design (`SPEC.md`).
- **Template**: Start from [BACKLOG.md](./resources/BACKLOG.md).
- **Rules**:
  - Maintain an ordered **Product Backlog** table for candidate evolutions, features, and bug reports (`Idea`, `Refining`, `Ready`, `In Downstream`, `Done`).
  - Complete the **Active Demand Brief** and **Definition of Ready (DoR)** before handing an item off to `SPEC.md`.
  - Keep the **Active Demand Brief** free of technical implementation details (file paths, schemas, or code).
  - **Audit finding reconciliation**: when audits run, maintain the `## Audit Finding Resolution` ledger in `workflow/BACKLOG.md` (status, evidence links such as commit/PR/test links, owner) per `software-audit`; never edit prior audit reports.

### 1. `workflow/<change-slug>/SPEC.md` — Define the Change

Create `workflow/<change-slug>/SPEC.md` first for any new feature, bug fix, or architectural change.

- **Purpose**: Align on scope, behavior, constraints, and acceptance criteria before writing code.
- **Template**: Start from [SPEC.md](./resources/SPEC.md).
- **Rules**:
  - State both **Goals** and **Non-Goals** to prevent scope creep.
  - Write testable **Acceptance Criteria** so completion is objective.
  - For bug fixes, document reproduction steps, expected vs. actual behavior, and root cause (once known).
  - **Backlog traceability**: Whenever a change originates from `workflow/BACKLOG.md`, immediately add a relative link to `./<change-slug>/` (e.g., ``[`<change-slug>/`](./<change-slug>/)``) on that backlog item's row (and Active Demand Brief, if present) and set its status to `In Downstream` so the Product Owner and reviewers can navigate directly to the change directory without scanning `workflow/`.

### 2. `workflow/<change-slug>/PLAN.md` — Map Execution Steps

Create `workflow/<change-slug>/PLAN.md` once `SPEC.md` is clear.

- **Purpose**: Translate the specification into concrete, ordered engineering steps.
- **Template**: Start from [PLAN.md](./resources/PLAN.md).
- **Rules**:
  - Reference `SPEC.md` requirements; do not duplicate the full spec.
  - Apply `planning-and-task-breakdown` to map affected files/modules, ordered implementation steps, and a concrete verification strategy (tests, linters, manual checks), and record significant architectural trade-offs as ADRs via `decision-records`.
  - Highlight risks, migrations, or rollback considerations if applicable.

### 3. `workflow/<change-slug>/TASKS.md` — Shard Large or Parallel Work (Conditional)

Create `workflow/<change-slug>/TASKS.md` **only** when at least one of these conditions holds:

1. The `PLAN.md` is too large or comprehensive to execute cleanly in a single pass.
2. The `PLAN.md` spans two or more distinct project scopes (e.g., frontend, backend, infra, or multiple packages), task types (`feature`, `bugfix`, `refactor`, `docs`), or independent deliverables that benefit from separate tracking.
3. Work can be split into independent units executed **in parallel or asynchronously** by different agents or contributors.

- **Template**: Start from [TASKS.md](./resources/TASKS.md).
- **Rules**:
  - Skip `TASKS.md` for small, linear changes where `PLAN.md` is sufficient.
  - Every task must specify an ID, status (`pending`, `in_progress`, `blocked`, `done`), dependencies, owned files/scope (to avoid merge conflicts between parallel agents), and clear done criteria.
  - Keep task statuses updated as work progresses.

### 4. `workflow/<change-slug>/REVIEW.md` — Record Code Review Findings

Create or update `workflow/<change-slug>/REVIEW.md` when a human or reviewing agent inspects the implemented changes.

- **Purpose**: Centralize actionable review observations (per `code-review`) that require attention before merging.
- **Template**: Start from [REVIEW.md](./resources/REVIEW.md).
- **Rules**:
  - Categorize every observation by severity (`blocker`, `major`, `minor`, `question`).
  - Point to exact file paths, line ranges, or symbols, and explain *why* the issue matters.
  - Track resolution status (`open`, `resolved`, `wontfix`) so nothing is lost across review rounds.

### 5. `workflow/<change-slug>/VALIDATION.md` — Product Delivery Validation (Conditional)

Create `workflow/<change-slug>/VALIDATION.md` after `REVIEW.md` is approved whenever `workflow/BACKLOG.md` was used or a Product Owner / stakeholder needs a structured handoff to validate the delivered value.

- **Purpose**: Translate the completed engineering delivery back into plain-language product outcomes, validation steps, and formal acceptance sign-off.
- **Template**: Start from [VALIDATION.md](./resources/VALIDATION.md).
- **Rules**:
  - Prepared by the Architect (or lead engineer) with a **Delivery Summary**, **Backlog Value Mapping**, and observable **How to Validate** scenarios.
  - Reviewed and signed off by the Product Owner (`Approved` or `Changes Requested`) before closing the cycle.

## Verification & Cleanup

Before considering a change (`workflow/<change-slug>/`) complete:

1. Every acceptance criterion in `workflow/<change-slug>/SPEC.md` is satisfied with fresh verification evidence per `verification-and-testing`.
2. All steps in `workflow/<change-slug>/PLAN.md` (and `workflow/<change-slug>/TASKS.md`, if used) are completed or explicitly deferred; for notable user-facing changes, check whether `CHANGELOG.md` should be updated per `changelog-management`.
3. All `blocker` and `major` items in `workflow/<change-slug>/REVIEW.md` are marked `resolved` (or `wontfix` with rationale).
4. If `workflow/<change-slug>/VALIDATION.md` is used, the Product Owner has marked it `Approved` (and updated the corresponding item status in `workflow/BACKLOG.md` to `Done`).
5. **Ask the user for final sign-off and cleanup**: Once the plan, tasks (if any), review, and validation (if used) are complete, explicitly ask the user if everything is ready and whether the completed `workflow/<change-slug>/` artifacts can be cleaned up.
   - **Never delete** the root `workflow/` directory, `workflow/.gitignore`, or `workflow/BACKLOG.md`.
   - When the user confirms cleanup for a completed change, **delete the completed `workflow/<change-slug>/` subdirectory** (along with its `SPEC.md`, `PLAN.md`, `TASKS.md`, `REVIEW.md`, `VALIDATION.md`, and `assets/`), without touching other active `workflow/<other-slug>/` subdirectories.
   - If `workflow/BACKLOG.md` was used, preserve the backlog table (keeping ongoing items), clear the deleted `./<change-slug>/` link (`—`) on the completed row so no dangling links remain, clear only the completed demand brief if appropriate, and remove completed-change files inside `workflow/assets/` that are no longer referenced by ongoing `BACKLOG.md` items.
6. If the change edits a `SKILL.md`, it follows `docs/skill-authoring.md`.
