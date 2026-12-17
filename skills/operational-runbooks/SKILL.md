---
name: operational-runbooks
description: >-
  Capture repeatable operational procedures, environment gotchas, and recovery
  or rollback steps as concise versioned runbooks in `docs/runbooks/`. Use when
  the user shares non-obvious setup workarounds, staging/production operational
  constraints, deployment steps, or incident recovery procedures worth keeping
  for future work. Do not use for recurring agent error classes (use
  `error-to-guardrail`), architectural trade-offs (use `decision-records`), or
  agent style preferences (use `agent-preferences`).
---

# Operational Runbooks

Turn tribal operational knowledge — environment quirks, manual procedures,
deployment preconditions, and recovery steps — into concise, actionable,
versioned runbooks under `docs/runbooks/`.

## When to Use / When Not to Use

- **Use when**: the user reveals or confirms a repeatable operational procedure,
  environment constraint, or recovery playbook that is not self-evident from
  code or scripts (e.g., "staging database resets every Monday at 03:00 UTC",
  "local webhook testing requires forwarding via tunnel X", "rollback procedure
  for failed queue migrations").
- **Do not use for**:
  - Recurring agent mistakes that can be prevented by tests, linters, or CI —
    use `error-to-guardrail`.
  - Architectural or design trade-offs — use `decision-records`.
  - Agent formatting, tone, or workflow preferences — use `agent-preferences`.
  - Routine tool discovery already handled by `environment-preflight`.

## Core Rules

1. **Storage (`docs/runbooks/<topic>.md` + index/pointer)**:
   - Store each runbook as a focused kebab-case file in `docs/runbooks/` (e.g.,
     `docs/runbooks/local-webhooks.md`, `docs/runbooks/db-rollback.md`).
   - Keep `docs/runbooks/README.md` as a short index when more than one runbook
     exists, and ensure `AGENTS.md` includes a one-line pointer to
     `docs/runbooks/` so agents discover operational constraints before acting.
   - **Never** reference unversioned `workflow/` paths or local backlog/task
     IDs from any runbook (when traceability is helpful, link only durable
     external tracker tickets via MCP/API/CLI or user links, per
     `spec-driven-workflow`).
2. **Actionable Runbook Structure**:
   - Keep each runbook concise and scannable with:
     - **When to use / Preconditions** — exact trigger and required access.
     - **Steps** — ordered, copy-pasteable commands or explicit manual actions.
     - **Verification** — how to confirm the procedure succeeded.
     - **Rollback / Gotchas** — known pitfalls and how to undo safely.
3. **Strict Secret & Safety Hygiene**:
   - **Never** write real secrets, API keys, tokens, passwords, private
     hostnames/IPs, or personal absolute paths into a runbook. Use placeholders
     (e.g., `<API_TOKEN>`, `<STAGING_HOST>`) and name the env var or secret
     manager key instead.
   - Mark destructive or production-impacting commands clearly as **manual /
     confirm before running**.
4. **Autonomy vs. Confirmation**:
   - **Explicit operational procedure or constraint** confirmed by the user:
     create or update the relevant runbook directly and report the exact file
     and summary.
   - **Uncertain or one-off workaround**: confirm with the user before saving
     it as a runbook.

## Workflow

1. **Classify the knowledge**: confirm it is repeatable operational or
   environment knowledge (not a code-level guardrail, ADR, or agent
   preference).
2. **Check certainty**: proceed directly if the procedure/constraint is
   confirmed as durable; otherwise ask briefly first.
3. **Inspect existing runbooks**: check `docs/runbooks/` to update an existing
   topic instead of creating duplicates.
4. **Write or update the runbook**: document preconditions, ordered steps,
   verification, and gotchas/rollback with zero secrets or `workflow/` links;
   update `docs/runbooks/README.md` (if multiple) and ensure `AGENTS.md` points
   to `docs/runbooks/`.
5. **Report clearly**: tell the user the exact runbook file created or updated.

## Output / Verification

- **Done when**:
  - The runbook is saved in `docs/runbooks/<topic>.md` with clear
    preconditions, steps, verification, and gotchas/rollback.
  - Zero secrets, credentials, absolute local paths, or `workflow/` links
    appear in the file.
  - `AGENTS.md` references `docs/runbooks/` for discoverability, and the user
    is informed of the exact edit.

## Guardrails / Anti-Patterns

- **Credential leakage**: pasting real tokens, passwords, or private endpoints
  into versioned runbooks.
- **Unverified commands**: documenting guessed commands without flagging them
  as unverified or confirming with the user.
- **Essay runbooks**: writing long narratives instead of scannable steps and
  verification checks.
- **Wrong artifact**: putting code/lint fixes in a runbook when they belong in
  automated checks (`error-to-guardrail`).

## References

- `environment-preflight` — read-only discovery of local tools and scripts.
- `error-to-guardrail` — recurring agent error classes (automated checks first).
- `decision-records` — hard-to-reverse architectural trade-offs
  (`docs/decisions/`).
- `docs/skill-authoring.md` — repository skill structure and trigger standards.
