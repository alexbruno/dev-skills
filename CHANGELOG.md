# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.2.0] - 2027-01-02

### Added

- `web-interface-development` skill in the stack-specific layer, covering semantic HTML and form construction, focus visibility, native component contracts, responsive CSS, layout stability, mobile-web behavior, and worst-case content, framework-neutral with setup detection mapping the rules onto the project's stack and six resources cited at the workflow steps that need them.

### Changed

- Credits updated for the sources distilled into the new skill: the `NOTICE` attribution record extends its existing entries and adds its first CC-BY 4.0 entry with attribution, license link, derivation note, and changes stated, and the README credits section names the three sources and points to `NOTICE`, implying no endorsement by the original authors.

## [1.1.0] - 2027-01-02

### Added

- `react-native-development` skill in the stack-specific layer, covering rendering correctness, virtualized list performance, native navigation, state architecture, gestures and animation, and native-feeling UI patterns, with a neutral React Native core and Expo specifics isolated in a dedicated resource.
- `NOTICE` file as the canonical attribution record for the sources distilled into the new skill, stating that they served as inspiration and base for original material adapted and rewritten in the package standard, together with a short README credits section pointing to it and implying no endorsement by the original authors.

### Changed

- Skill catalog restructured into three layers, core engineering, interface and design, and stack-specific, which compose with the existing lifecycle organization rather than replacing it.
- Package positioning updated to state that most skills are stack-agnostic software-engineering skills, with a dedicated layer of stack-specific skills composed with an interface and design layer that applies across platforms.
- `npm-version-management` moved to the stack-specific layer, since its rules apply only to Node.js, JS, and TS projects using npm; its catalog placement changed and the skill itself is unchanged.
- Genericity rule added to the authoring documentation: skills never reference any client, employer, project, product, or application, and named technologies, platforms, libraries, and public design systems appear only as subject matter or clearly framed recommendations.

## [1.0.0] - 2027-01-01

### Added

- Initial stable release of the `dev-skills` suite (21 modular, stack-agnostic agent skills) covering spec-driven development, role-based collaboration (`product-owner`, `architect`, `developer`), codebase indexing, evidence-based verification, software auditing, and durable project memory.
- Skill authoring standard (`docs/skill-authoring.md`), deterministic local validator (`scripts/validate.py`) with unit tests (`scripts/test_validate.py`), and GitHub Actions validation workflow with Snyk local inspection.
- Dead-code and unused-artifact cleaning guidance in `code-simplification`, while explicitly preserving commented-out code blocks for developer recovery.

### Changed

- Renamed Product Backlog item statuses to `Backlog` -> `Refining` -> `Todo` -> `In Progress` -> `Done` across `spec-driven-workflow`, `product-owner`, `architect`, and `README.md`.
- Tightened local skill validation and authoring checks (#1).

[Unreleased]: https://github.com/alexbruno/dev-skills/compare/v1.2.0...HEAD
[1.2.0]: https://github.com/alexbruno/dev-skills/releases/tag/v1.2.0
[1.1.0]: https://github.com/alexbruno/dev-skills/releases/tag/v1.1.0
[1.0.0]: https://github.com/alexbruno/dev-skills/releases/tag/v1.0.0
