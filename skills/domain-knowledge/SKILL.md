---
name: domain-knowledge
description: >-
  Capture ubiquitous language, domain terminology, and durable business
  invariants in versioned project docs so agents stop misnaming concepts or
  violating business rules across sessions. Use when the user defines a domain
  term, clarifies an entity boundary, or states a non-obvious business rule. Do
  not use for architectural trade-offs (use `decision-records`), agent style
  preferences (use `agent-preferences`), or recurring agent bug classes (use
  `error-to-guardrail`).
---

# Domain Knowledge

Persist business terminology (ubiquitous language), entity boundaries, and
non-obvious business invariants into versioned documentation so every agent
session speaks the same domain language and respects the same business rules.

## When to Use / When Not to Use

- **Use when**: the user clarifies a domain term, disambiguates two similar
  concepts, defines state transitions, or states a business invariant not
  obvious from the code alone (e.g., "`Account` is the billing customer,
  `Workspace` is the environment — never call it `Tenant`", "promotional
  discounts never stack with referral coupons", "orders can only be canceled
  before invoice issuance").
- **Do not use for**:
  - Architectural or technical trade-offs — use `decision-records`.
  - Agent formatting, communication, or workflow preferences — use
    `agent-preferences`.
  - Recurring agent error classes that belong in tests, linters, or CI — use
    `error-to-guardrail`.
  - Ephemeral feature requirements scoped to one change — those belong in
    `workflow/<change-slug>/SPEC.md` until promoted to durable domain truth.

## Core Rules

1. **Storage (`docs/domain.md` + pointer in `AGENTS.md`)**:
   - Store domain terms and invariants in `docs/domain.md` (or the repository's
     existing domain/glossary doc if one already exists, e.g.,
     `docs/glossary.md`).
   - Organize `docs/domain.md` into two concise sections:
     - `## Ubiquitous Language` — canonical terms, crisp definitions, and
       explicit "do not confuse with / avoid calling" notes.
     - `## Business Invariants & Rules` — durable domain rules, state
       transitions, and edge-case constraints.
   - Ensure `AGENTS.md` includes a one-line pointer to `docs/domain.md` so
     future agent sessions discover it automatically.
   - **Never** mix domain knowledge into ADRs (`docs/decisions/`) and **never**
     reference unversioned `workflow/` paths or local backlog/task IDs (when
     traceability is helpful, link only durable external tracker tickets via
     MCP/API/CLI or user links, per `spec-driven-workflow`).
2. **Autonomy vs. Confirmation**:
   - **Explicit domain truth** (the user clearly defines a canonical term or
     permanent business rule): record it directly and report the exact entry
     and file updated.
   - **Tentative or hypothetical rule** (brainstorming, "maybe we should…"):
     confirm with the user before writing to `docs/domain.md`.
3. **Deduplication & Precision**:
   - Read existing entries before writing; refine or replace outdated
     definitions instead of appending contradictions.
   - Keep each entry concise, factual, and grounded in what the user confirmed
     or what the codebase enforces — never invent unverified business rules.
   - Never store customer PII, secrets, or proprietary credentials.

## Workflow

1. **Classify the clarification**: confirm it is a durable domain term, entity
   boundary, or business invariant (not an ADR, agent preference, or one-off
   feature note).
2. **Check certainty**: proceed directly if stated as canonical domain truth;
   otherwise confirm briefly with the user first.
3. **Inspect existing docs**: read `docs/domain.md` (or existing glossary) to
   avoid duplicates or conflicting definitions.
4. **Record concisely**: add or update the entry under `## Ubiquitous Language`
   or `## Business Invariants & Rules`, and ensure `AGENTS.md` points to
   `docs/domain.md`.
5. **Apply immediately & report**: use the canonical term/invariant in the
   current task right away and show the user the exact entry added.

## Output / Verification

- **Done when**:
  - The term or business invariant is recorded concisely without contradictions
    in `docs/domain.md` (or existing domain doc).
  - `AGENTS.md` references `docs/domain.md` for future sessions.
  - No PII, secrets, or unversioned `workflow/` references were added.
  - The user is informed of the exact update.

## Guardrails / Anti-Patterns

- **Speculative rules**: inventing or inferring business invariants the user
  did not confirm.
- **Wrong artifact**: placing domain definitions inside `docs/decisions/`
  (ADRs) or bloating `AGENTS.md` with full domain manuals.
- **Stale contradictions**: adding a new rule without updating a conflicting
  older definition.
- **Mixing temporary scope**: dumping one-off sprint requirements into
  `docs/domain.md`.

## References

- `decision-records` — hard-to-reverse architectural trade-offs
  (`docs/decisions/`).
- `agent-preferences` — standing agent style and workflow preferences
  (`AGENTS.md`).
- `error-to-guardrail` — recurring agent error classes (automated checks first).
- `docs/skill-authoring.md` — repository skill structure and trigger standards.
