# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2027-01-01

### Added

- Initial stable release of the `dev-skills` suite (21 modular, stack-agnostic agent skills) covering spec-driven development, role-based collaboration (`product-owner`, `architect`, `developer`), codebase indexing, evidence-based verification, software auditing, and durable project memory.
- Skill authoring standard (`docs/skill-authoring.md`), deterministic local validator (`scripts/validate.py`) with unit tests (`scripts/test_validate.py`), and GitHub Actions validation workflow with Snyk local inspection.
- Dead-code and unused-artifact cleaning guidance in `code-simplification`, while explicitly preserving commented-out code blocks for developer recovery.

### Changed

- Renamed Product Backlog item statuses to `Backlog` -> `Refining` -> `Todo` -> `In Progress` -> `Done` across `spec-driven-workflow`, `product-owner`, `architect`, and `README.md`.
- Tightened local skill validation and authoring checks (#1).

[Unreleased]: https://github.com/alexbruno/dev-skills/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/alexbruno/dev-skills/releases/tag/v1.0.0
