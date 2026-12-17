---
name: decision-records
description: >-
  Document significant technical and architectural decisions as lightweight
  Architecture Decision Records (ADRs). Use this skill when
  `workflow/<change-slug>/SPEC.md` or `workflow/<change-slug>/PLAN.md`
  introduces a hard-to-reverse choice, cross-cutting
  trade-off, new dependency, or protocol/schema change worth preserving for
  future contributors.
---

# Decision Records (ADRs)

Capture **why** important technical decisions were made—along with alternatives considered and trade-offs accepted—in concise, immutable Markdown records.

## When to Create an ADR

Create an ADR when a change involves:

- A **hard-to-reverse** architectural or data-model choice.
- A **cross-cutting trade-off** affecting multiple modules, services, or teams.
- Adding or replacing a core dependency, protocol, storage engine, or integration pattern.

**Skip ADRs** for routine implementation details, local refactorings, or easily reversible choices—those belong in `workflow/<change-slug>/PLAN.md` or code comments. Also do **not** use ADRs for standing agent/style preferences (use `agent-preferences`), domain glossaries/business invariants (use `domain-knowledge`), or operational procedures (use `operational-runbooks`).

## Storage & Naming

- Store records in `docs/decisions/` (or `docs/adr/` if the repository already uses that convention).
- Name files sequentially with a lowercase hyphenated slug:
  `docs/decisions/0001-short-decision-title.md`
- Start from the template in [ADR.md](./resources/ADR.md).

## Rules

1. **Versioned & self-contained (never link to `workflow/`)**: ADRs are committed to Git and must stand on their own. **Never** link to or depend on unversioned local `workflow/` artifacts inside an ADR (references may only point *from* `workflow/` to an ADR, never the reverse). When traceability is helpful, link only to durable, shared sources: other ADRs, committed docs, commits, GitHub Issues/PRs, or cards/tickets from any project-management system (e.g., Jira, Linear, Trello) accessed via MCP, CLI, or user-provided links.
2. **Keep it concise**: Focus on context, decision, alternatives rejected, and consequences—avoid turning an ADR into a tutorial or full specification.
3. **Immutable history**: Once accepted, do not rewrite an old ADR's intent; if a decision changes later, create a new ADR that marks the previous one as `Superseded by <ADR-XXXX>`.
