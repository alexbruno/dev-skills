# dev-skills

Curated agent skills for **spec-driven development**, **evidence-based verification**, **rapid onboarding to unfamiliar stacks**, and **eliminating recurring agent errors**. Most skills are stack-agnostic software-engineering skills; a dedicated layer adds stack-specific skills for the platforms you build on, composed with an interface and design layer that applies across platforms.

## Installation

These skills are designed to work together as a connected system. Install the full skill suite into your project using the `skills` CLI, and your agent will activate the relevant skills as needed:

```bash
npx skills add alexbruno/dev-skills
```

## Usage Examples

Once installed, prompt your agent naturally. Here are a few high-leverage starting points:

- **Onboard & Index a Repository** (`environment-preflight`, `codebase-indexing`):
  > "Run an environment preflight on this repository and index the codebase so you have full context before we start."
- **Product Owner: Frame a Backlog Item** (`product-owner`):
  > "Act as the Product Owner for this project and let's frame a new backlog item for adding webhook notifications."
- **Architect: Spec & Detailed Plan** (`architect`, `spec-driven-workflow`, `planning-and-task-breakdown`):
  > "Act as the Architect, pick the Todo item from the backlog, and create a detailed spec and plan before writing any code."
- **Developer: Implement an Existing Plan** (`developer`, `incremental-implementation`, `verification-and-testing`):
  > "Act as the Developer and implement the webhook notifications plan prepared by the Architect, verifying each step as you go."
- **Architect: Coordinate Parallel Developer Subagents** (`architect`, `developer`, `code-review`):
  > "Act as the Architect and dispatch Developer subagents to execute the plan by running non-conflicting tasks in parallel, then review the results."
- **Run a Software Audit** (`software-audit`):
  > "Act as the Software Auditor and perform a comprehensive security and architecture audit of this repository, saving a report for review."
- **Persist Preferences & Domain Rules** (`agent-preferences`, `domain-knowledge`):
  > "From now on in this project, always use `pnpm` instead of `npm` and always call billing customers `Account` (never `Tenant`). Record these permanently."

### Practical Tips

- **Sync with your project tracker via MCP**: Connect your agent to Jira, Linear, Trello, GitHub Issues, or any other project-management system via MCP and ask it to mirror and synchronize tickets with the local workflow (`product-owner`, `spec-driven-workflow`). Your agent stays aligned with the team's live board, local planning files stay untracked in Git, and versioned records like ADRs (`decision-records`) can link straight back to those tickets.
- **Let durable memory compound across sessions**: Whenever you correct a recurring habit, clarify a business rule, or share an environment gotcha, tell the agent to persist it (`agent-preferences`, `domain-knowledge`, `operational-runbooks`, `error-to-guardrail`). Each session starts with better context and fewer repeated instructions.
- **Install CodeGraph and Repomix for faster discovery**: On medium and large repositories, pre-installing `codegraph` and `repomix` lets `codebase-indexing` replace brute-force file scans with structural symbol queries and a single-file Markdown snapshot, improving accuracy and saving tokens. If either tool is not yet installed in your environment, `codebase-indexing` will never install packages automatically; instead, it explains the value of having both indexes available and shares official setup links so you can install them yourself.

## How the Skills Work Together

The repository is organized as a modular engineering system rather than disconnected prompts. Each skill owns one job (see [Skill Authoring Standard](./docs/skill-authoring.md)) and composes along the delivery lifecycle.

The catalog is organized in three layers that compose with this lifecycle rather than replacing it. Core engineering skills drive the workflow itself, while interface and design skills and stack-specific skills supply the discipline and platform rules the workflow applies: `developer` implements against the applicable layer, and `code-review` checks the result against it.

```mermaid
flowchart TB
    P(["<b>0. Product Framing</b> <i>(optional)</i><br/>product-owner"])

    subgraph plan["Plan & Discover"]
        direction LR
        A["<b>1. Discovery & Onboarding</b><br/>environment-preflight<br/>codebase-indexing<br/>unfamiliar-stack-onboarding"]
        B["<b>2. Spec & Planning</b><br/>architect<br/>spec-driven-workflow<br/>planning-and-task-breakdown<br/>decision-records"]
        A --> B
    end

    subgraph deliver["Build, Verify & Learn"]
        direction LR
        C["<b>3. Incremental Build</b><br/>developer<br/>incremental-implementation<br/>code-simplification<br/>systematic-debugging"]
        D["<b>4. Verify, Review & Audit</b><br/>verification-and-testing<br/>code-review<br/>software-audit"]
        E["<b>5. Learn & Release</b><br/>error-to-guardrail<br/>agent-preferences<br/>domain-knowledge<br/>operational-runbooks<br/>changelog-management"]
        C --> D --> E
        D -.->|"Iterate"| C
    end

    subgraph stack["Stack-Specific Skills"]
        direction LR
        H["<b>Web</b><br/>web-interface-development"]
        F["<b>React Native</b><br/>react-native-development"]
        G["<b>Node.js / JS / TS with npm</b><br/>npm-version-management"]
        H ~~~ F ~~~ G
    end

    P --> plan
    plan -->|"Scoped spec & plan"| deliver
    deliver -.->|"Guardrails, preferences & docs"| plan
    deliver ~~~ stack
    stack -.->|"Stack rules compose into the build"| C
```

- **Lean / Solo Mode (default for fast sprints)**: Start with `environment-preflight` and `codebase-indexing` (+ `unfamiliar-stack-onboarding` on new stacks), scope work with `spec-driven-workflow` (`SPEC.md` & `PLAN.md`), build in verified slices (`incremental-implementation` + `verification-and-testing`), and capture durable lessons as deterministic checks (`error-to-guardrail`) or versioned project knowledge (`agent-preferences`, `domain-knowledge`, `operational-runbooks`, `decision-records`).
- **Multi-Role / Governance Mode (optional)**: Add `product-owner` (`workflow/BACKLOG.md` & `VALIDATION.md`), `architect` (specification, planning, review), `developer` (focused implementation), and `software-audit` (`workflow/audits/<Audit ID>.md`) when larger initiatives or multi-agent coordination warrant them.
- **Zero Repo Pollution & One-Way References**: `workflow/` is self-ignored via a dedicated `workflow/.gitignore` (`*`), keeping local planning artifacts out of Git without modifying the repository's root `.gitignore`. Versioned files (code, ADRs, docs, commits) never link back to unversioned `workflow/` paths.
- **Safety & Advisory Guardrails**: Skills never auto-install third-party packages, never mutate host/MCP configuration, never run destructive release/Git commands automatically, and enforce strict secret hygiene (`<REDACTED>` / placeholders) in audit reports and runbooks.

### Skill Interactions & Handoffs

- **Discovery → Context & Stack**:
  - `environment-preflight` verifies local toolchains first, then hands off to `codebase-indexing` (CodeGraph + Repomix context before brute-force file scans).
  - `environment-preflight` also points to `operational-runbooks` (existing `docs/runbooks/` quirks) and `unfamiliar-stack-onboarding` (when entering a new language or framework).
- **Product → Architecture → Execution**:
  - `product-owner` frames backlog value (`workflow/BACKLOG.md`) and aligns terminology with `domain-knowledge`.
  - `architect` translates intent via `spec-driven-workflow`, `planning-and-task-breakdown`, and `decision-records`.
  - `developer` executes slices with `incremental-implementation`, `code-simplification`, `verification-and-testing`, and `systematic-debugging`.
- **Build → Verify → Review**:
  - `incremental-implementation` requires fresh `verification-and-testing` evidence per slice and escalates unexpected failures to `systematic-debugging`.
  - `code-review` evaluates diffs under `code-simplification` (KISS-first, SOLID contextual), uses `codebase-indexing` for impact/dependency checks, and requires `verification-and-testing` evidence before approval.
- **Feedback → Durable Memory**:
  - `systematic-debugging` and `code-review` feed recurring agent error classes into `error-to-guardrail` (automated checks first).
  - `agent-preferences` captures standing user/team rules in `AGENTS.md`.
  - `domain-knowledge` captures ubiquitous language and business invariants in `docs/domain.md`.
  - `decision-records` captures hard-to-reverse architectural trade-offs in `docs/decisions/`.
  - `operational-runbooks` captures repeatable operational procedures in `docs/runbooks/`.
- **Delivery → Release**:
  - Completed user-facing changes prompt `changelog-management` (`CHANGELOG.md`).
  - For Node.js/JS/TS projects only, `changelog-management` and `npm-version-management` pair optionally so release notes are recorded before cutting an `npm version` tag.
- **Audit → Reconciliation**:
  - `software-audit` uses `environment-preflight`, `codebase-indexing`, `code-simplification`, and `verification-and-testing` evidence to write immutable reports in `workflow/audits/`.
  - For bugs/regressions or recurring error classes surfaced in an audit, recommendations hand off to `systematic-debugging` and `error-to-guardrail`, while `product-owner`, `architect`, and `developer` reconcile findings with evidence in `workflow/BACKLOG.md`.

## Available Skills (23)

The catalog has three layers. **Core Engineering Skills** govern how projects are discovered, specified, built, verified, and remembered, independent of the stack being built. **Interface & Design Skills** carry interface discipline that applies across platforms, and that layer gains its own group below as its skills ship. **Stack-Specific Skills** carry rules dedicated to one stack, named in each description. Layers compose with the delivery lifecycle rather than replacing it: the core group keeps its lifecycle subheadings, which say when in the flow a skill acts, while the layer says what a skill is bound to.

### Core Engineering Skills

#### Discovery & Stack Onboarding

| Skill | Description |
| :--- | :--- |
| [`environment-preflight`](./skills/environment-preflight/SKILL.md) | Inspect project stack and verify shell/CLI access to required development tools, notifying the user of any gaps without mutating the system. |
| [`codebase-indexing`](./skills/codebase-indexing/SKILL.md) | Index, synchronize, and query a codebase using pre-installed CodeGraph (`.codegraph/`) and Repomix (`.codegraph/repomix-output.md`, with root fallback) binaries, guiding users to official docs when missing. |
| [`unfamiliar-stack-onboarding`](./skills/unfamiliar-stack-onboarding/SKILL.md) | Learn the local idiom of an unfamiliar language/framework, establish the fastest feedback loop, and prove a working vertical slice before abstracting. |

#### Workflow, Planning & Roles

| Skill | Description |
| :--- | :--- |
| [`spec-driven-workflow`](./skills/spec-driven-workflow/SKILL.md) | Default engineering workflow using `workflow/.gitignore` (`*`), root `workflow/BACKLOG.md`, and scoped `workflow/<change-slug>/` artifacts (`SPEC.md`, `PLAN.md`, `TASKS.md`, `REVIEW.md`, `VALIDATION.md`). |
| [`planning-and-task-breakdown`](./skills/planning-and-task-breakdown/SKILL.md) | Stack-agnostic, read-only execution planning and task decomposition aligned with `SPEC.md`, `PLAN.md`, and conditional `TASKS.md`. |
| [`decision-records`](./skills/decision-records/SKILL.md) | Document significant architectural and technical trade-offs as lightweight, immutable ADRs in `docs/decisions/`. |
| [`architect`](./skills/architect/SKILL.md) | Optional Software Architect role owning specification, high-level architecture, execution planning, task sharding, and code review in `workflow/<change-slug>/`. |
| [`developer`](./skills/developer/SKILL.md) | Optional Software Developer role owning focused code implementation, testing, and review remediation against an Architect's `workflow/<change-slug>/` plan. |
| [`product-owner`](./skills/product-owner/SKILL.md) | Optional Scrum/Kanban Product Owner role for backlog framing (`workflow/BACKLOG.md`) and delivery value validation (`VALIDATION.md`). |

#### Implementation & Debugging

| Skill | Description |
| :--- | :--- |
| [`incremental-implementation`](./skills/incremental-implementation/SKILL.md) | Build features and refactorings in small, verified vertical slices aligned with `PLAN.md` and `TASKS.md`. |
| [`code-simplification`](./skills/code-simplification/SKILL.md) | Canonical KISS-first doctrine (with SOLID as a contextual OOP heuristic) to simplify code and clean dead/unused code without changing behavior. |
| [`systematic-debugging`](./skills/systematic-debugging/SKILL.md) | Root-cause analysis, failing regression tests, and disciplined debugging before applying fixes. |

#### Verification, Review & Auditing

| Skill | Description |
| :--- | :--- |
| [`verification-and-testing`](./skills/verification-and-testing/SKILL.md) | Evidence-based verification gates requiring fresh command/output proof and meaningful test coverage before any completion claim. |
| [`code-review`](./skills/code-review/SKILL.md) | Structured, seven-axis code review aligned with `spec-driven-workflow` (`SPEC.md`, `PLAN.md`, `REVIEW.md`), with untrusted PR input guardrails. |
| [`software-audit`](./skills/software-audit/SKILL.md) | On-demand comprehensive quality and security audit across nine dimensions, writing immutable, secret-redacted reports to `workflow/audits/<Audit ID>.md`. |

#### Continuous Improvement & Release Hygiene

| Skill | Description |
| :--- | :--- |
| [`error-to-guardrail`](./skills/error-to-guardrail/SKILL.md) | Convert recurring agent error classes into the cheapest deterministic guardrail in strict priority order: automated check (test/lint/typecheck/CI) > `AGENTS.md`/config rule > skill note. |
| [`agent-preferences`](./skills/agent-preferences/SKILL.md) | Persist standing user engineering, style, and workflow preferences under `## Agent Preferences` in `AGENTS.md` (with optional `docs/conventions.md` overflow) so durable instructions never have to be repeated across sessions. |
| [`domain-knowledge`](./skills/domain-knowledge/SKILL.md) | Capture ubiquitous language, domain terminology, and durable business invariants in `docs/domain.md` (referenced from `AGENTS.md`) so agents share the project's domain vocabulary and rules. |
| [`operational-runbooks`](./skills/operational-runbooks/SKILL.md) | Document repeatable operational procedures, environment constraints, and recovery/rollback steps as concise, secret-free runbooks in `docs/runbooks/` (referenced from `AGENTS.md`). |
| [`changelog-management`](./skills/changelog-management/SKILL.md) | Standardized changelog maintenance following Keep a Changelog and SemVer in `CHANGELOG.md`. |

### Stack-Specific Skills

| Skill | Description |
| :--- | :--- |
| [`web-interface-development`](./skills/web-interface-development/SKILL.md) | For the web: build and fix interfaces that are semantic, responsive, and resilient to real data, covering HTML and forms, focus, native components, responsive CSS, layout stability, mobile-web behavior, and worst-case content, framework-neutral with setup detection mapping the rules onto the project's stack. |
| [`react-native-development`](./skills/react-native-development/SKILL.md) | For React Native: build and fix interfaces that render correctly, scroll smoothly, and feel native, covering rendering correctness, virtualized lists, native navigation, state architecture, gestures, and animation, with Expo-specific mechanisms isolated in a resource. |
| [`npm-version-management`](./skills/npm-version-management/SKILL.md) | For Node.js, JS, and TS projects using npm: advisory policy for the `npm version` workflow, detecting manual `package.json` version edits or Git tag drift via read-only checks and guiding the user without running destructive commands. |

## Authoring Standard

All skills follow [docs/skill-authoring.md](./docs/skill-authoring.md) (one skill = one job, concise frontmatter with positive/negative triggers, context-budget discipline).

## Credits

Some skills in this package were distilled from open references that served as inspiration and base for original skills written in this package's standard and voice, rather than copied: `emilkowalski/skills`, `vercel-labs/agent-skills`, and Modern Web Guidance. See [NOTICE](./NOTICE) for license texts and adaptation notes. Crediting these sources does not imply endorsement by their authors.
