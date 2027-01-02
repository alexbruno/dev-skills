---
name: web-interface-development
description: >-
  Build and fix web interfaces that are semantic, responsive, and resilient to real data: HTML and forms, focus, native components, responsive CSS, layout stability, mobile-web behavior, and worst-case content. Use when implementing or reviewing pages, components, or forms, or when a site jumps, zooms, flashes, or feels wrong on a phone. Do not use for React Native, backend or API code, or visual direction.
---

# Web Interface Development

Build and fix web interfaces that are semantic, responsive, resilient to real data, and free of the small defects that make a site feel broken on a phone: unlabeled controls, invisible focus, inputs that zoom, content that jumps while loading, hover stuck after a tap, layouts collapsing under a long name or an empty list. This skill owns semantic HTML and form construction, focus visibility and keyboard paths as build defaults, native component contracts, responsive CSS layout, mobile-web platform behavior, layout stability, worst-case content handling, and build-time performance and security defaults. It is framework-neutral: the rules are stated in HTML, CSS, and JavaScript platform terms, and setup detection decides how they map onto the project.

## When to Use / When Not to Use

- **Use when**: implementing or reviewing pages, components, or forms; choosing between a native element and a library component; laying out responsively; or diagnosing why a site jumps, zooms, flashes, or feels wrong on a phone.
- **Do not use for**: React Native interfaces, which belong to `react-native-development`; backend, API, database, or authentication-system code (forms here are the interface contract, not the endpoint); or release operations, which belong to `operational-runbooks`.
- Visual direction, typography and color systems, and design tokens as a system belong to `interface-design`; behavior specification, flows, state inventories, and motion decisions belong to `interaction-design`; WCAG auditing, severity, and audit reporting belong to `accessibility-audit`. Those skills are not in the package yet, so the accessibility, motion, and visual-direction material here is a labeled applied summary, replaced by references when each canonical skill ships.

## Core Rules

- **Semantic elements before ARIA.** A `button` acts, an `a` navigates, a `label` names its control, a `table` holds tabular data. Never a clickable `div` or `span`; ARIA fills gaps the platform leaves, it does not replace elements that already carry the behavior.
- **Every control is labeled and every icon button is named.** Decorative icons and images are hidden from assistive technology or carry empty alternative text; meaningful media carries captions or a transcript where applicable.
- **Focus is always visible.** Style `:focus-visible`, never remove the outline without a replacement of equal prominence, and never let sticky chrome cover the focused element.
- **Forms respect the platform.** Correct input types, `inputmode`, meaningful names, and autocomplete tokens; paste is never blocked; errors appear inline next to the field, name the fix, and focus moves to the first error on submit.
- **Prefer native platform elements over library components** wherever the platform provides a contract: dialog, popover, invoker commands, details, native inputs. A library component has to re-earn focus, keyboard, dismissal, and assistive-technology behavior the platform gives for free.
- **Every feature short of Baseline Widely available ships with its fallback** or an explicit support-policy decision recorded for the project. Feature-detect before loading any fallback, verify current support against the project policy when the decision matters, and say when support could not be verified. No frozen status table: statuses age.
- **Reserve layout space before content arrives.** Nothing moves that the user did not move: dimensions for media, skeletons sized to real content, previous data kept during refetch, width reserved for changing labels and counts.
- **Hover is gated, press feedback is immediate.** Hover styles live behind capability queries so they cannot stick after a tap, and press feedback lands on pointer-down, not on release.
- **Zoom is never disabled.** Fix input zoom at the cause, the input font size, never with viewport settings that take zoom away from everyone.
- **The URL reflects shareable state.** Filters, tabs, pagination, and expanded panels that a user would link to belong in the URL, and links are real links that open in a new tab on request.
- **Destructive actions are confirmed or undoable**, never immediate and irreversible in one tap.
- **User content is escaped or sanitized, never rendered raw.** Untrusted HTML goes through the project's existing sanitizing mechanism; there is no shortcut sink.
- **Reduced motion is honored wherever motion exists**, shipped with the animation rather than as a follow-up. This is an applied summary; motion decisions belong to `interaction-design`.

## Workflow

1. **Detect the actual setup before applying any rule.** Read the project manifests and configuration to establish the framework, the rendering model (server-rendered, hydrated, client-only, or static), the CSS approach, the component library if any, the browser support policy, and the locales served. Map each rule onto that setup instead of assuming a stack. If the codebase or stack is unfamiliar, apply `unfamiliar-stack-onboarding` first: learn the local idiom and prove a working slice before abstracting. Never assume a framework, library, support floor, or locale the project does not declare.
2. **State the slice and its evidence.** Work in small, verified increments per `incremental-implementation`, and apply the KISS-first doctrine in `code-simplification`: KISS is the master philosophy, SOLID is a contextual heuristic for object-oriented design, and KISS/YAGNI win ties. Name what will be observed in the browser and on a phone when the slice is done.
3. **Build or review markup against the rulebook.** Read [resources/interface-rules.md](resources/interface-rules.md) when writing or reviewing markup: semantic structure, labels and names, focus, image dimensions and priority, empty states, URL state, dark-mode mechanics, locale formatting, hydration safety, interface text, and the build-time performance and security defaults. A review task works its closing review pass list top to bottom and reports through `code-review`, findings with location, evidence, and fix.
4. **Choose components and forms by native contract first.** Read [resources/native-components-and-forms.md](resources/native-components-and-forms.md) when choosing or building a component or form: dialog, popover, menu, tooltip, tabs, accordion, drawer, toast, skeleton, and spinner contracts with focus, keyboard, dismissal, and fallback obligations; anchor positioning with its fallback; form construction in depth; and the compact web-components checklist.
5. **Lay out responsively by container, not by device.** Read [resources/responsive-css.md](resources/responsive-css.md) at the layout step: flex, grid, and intrinsic-sizing decisions, container and style queries with fallbacks, fluid scaling, parent styling, overflow and truncation, responsive tables, sticky headers, scroll affordances, and token mechanics at CSS depth only.
6. **Reserve space wherever data, fonts, or media load.** Read [resources/layout-stability.md](resources/layout-stability.md) when a surface loads anything asynchronously: final size known before content arrives, font fallback metrics, async blocks and skeletons, tabular numbers, interaction-state shifts, scrollbar gutter, server-versus-client layout, and scroll anchoring.
7. **Run the mobile-web pass before calling it done.** Read [resources/mobile-web.md](resources/mobile-web.md) when checking phone behavior: sticky hover, tap highlight paired with real press feedback, viewport units, input zoom, software-keyboard overlap, overscroll scoping, safe areas, control text selection, carousel axis ownership, and browser-chrome theming. Emulation cannot verify any of it.
8. **Run the worst-case data pass before calling a screen done.** Read [resources/worst-case-data.md](resources/worst-case-data.md) and put plausible worst cases through every field: long and short names, missing optional fields, counts of zero, one, and very large, unbroken identifiers, non-Latin and right-to-left text, translated labels, broken media, and empty and huge collections, at real container width, narrow phone width, widest layout, raised text size, dark mode, and RTL where supported.
9. **Diagnose before patching.** For a jump, zoom, flash, or wrong rendering, apply `systematic-debugging`: reproduce, isolate, and prove the root cause before changing code. A shift is usually the element above or beside the one that moved changing size, not the moved element itself.
10. **Verify in the browser and on device, then report evidence.** Follow `verification-and-testing`: fresh evidence after the final edit, with command, observed result, and what was not verified stated plainly. Keyboard path, focus visibility, loading under throttling, and phone behavior are observed, not inferred from code.

## Output / Verification

Done means all of the following, with evidence rather than assertion:

- Markup is semantic, every control is labeled, every icon button is named, and the whole surface works by keyboard with visible focus that sticky chrome never covers.
- Components use native contracts where the platform provides them, each non-Baseline feature carries its fallback or a recorded support decision, and forms validate after interaction with inline errors and focus on the first error.
- Layout holds at real container width, narrow phone width, and widest supported layout, under long, empty, and translated content, at raised text size and in dark mode.
- Nothing moves that the user did not move while data, fonts, and media load under throttling, watched in the browser rather than only measured.
- Phone behavior is verified on a real device: no stuck hover, no input zoom, no keyboard-covered submit, safe areas respected. If no device was available, say so and mark mobile behavior as not verified.
- Typecheck, lint, and tests pass, and the report names the browsers, widths, and device used, plus anything that could not be verified.

A passing typecheck alone is not done. A review reports through `code-review` instead of inventing a second report format inside this skill.

## Guardrails / Anti-Patterns

- Never add a package, polyfill, or component library without explicit user approval naming what and where. A library or polyfill named in this skill is a recommendation to evaluate against what the project already has and against the native contract, never an instruction to adopt it. Feature-detect before loading any approved fallback; never load one unconditionally, and never load code from a CDN as an automatic step.
- Never expose a dev server beyond localhost without explicit user approval, on a trusted local network, and stop it when testing ends. Prefer the project's documented device-testing route when one exists.
- Never send telemetry, analytics, beacons, or error reports anywhere without explicit user approval of what is sent and where. Measurement stays with the project's existing setup.
- Never declare mobile behavior fixed from device emulation alone, and never judge layout stability on a fast connection with a warm cache.
- Never disable zoom, block paste, remove focus outlines without replacement, or gate an action behind hover or a gesture with no tap, click, and keyboard alternative.
- Do not rebuild in script what the platform already provides: modal dialog, popover dismissal, disclosure, native select and inputs, scroll snap, and form validation timing.
- Do not freeze Baseline statuses, browser versions, or support dates into project code or comments as if they stay true; verify at use time against the stated policy.
- Credential-shaped guidance in this skill is interface markup guidance only. It never authorizes handling anyone's credentials, collecting payment data, or sending anything anywhere outside the product's approved flows.

## References

- [resources/interface-rules.md](resources/interface-rules.md): semantic structure, labels and names, focus, images, content and empty states, navigation and URL state, dark-mode mechanics, locale formatting, hydration safety, hover and contrast, interface text, build-time performance and security defaults, and the closing review pass list.
- [resources/native-components-and-forms.md](resources/native-components-and-forms.md): dialog, popover, menu, tooltip, tabs, accordion, drawer, toast, skeleton, and spinner contracts, anchor positioning and its fallback, form construction in depth, and the web-components checklist.
- [resources/responsive-css.md](resources/responsive-css.md): layout decision rules, container and style queries, fluid scaling, parent styling, overflow and truncation, responsive tables, sticky headers, scroll affordances, token mechanics, and animating to intrinsic sizes.
- [resources/mobile-web.md](resources/mobile-web.md): the phone-behavior defect catalog, capability queries over device sniffing, viewport units, input zoom, keyboard overlap, overscroll, safe areas, and the emulation caveat.
- [resources/layout-stability.md](resources/layout-stability.md): reserving final size, font metrics, media dimensions, async blocks and skeletons, tabular numbers, interaction-state shifts, scrollbar gutter, server-versus-client layout, scroll anchoring, third-party slots, and the measurement caveat.
- [resources/worst-case-data.md](resources/worst-case-data.md): plausible worst cases per field, the truncate, wrap, or clamp decision, locale-aware pluralization and formatting, and the check widths and conditions.
- Canonical concepts: `code-simplification` for KISS-first doctrine, `incremental-implementation` for slice discipline, `verification-and-testing` for evidence standards, `systematic-debugging` for root-cause work, `unfamiliar-stack-onboarding` for entering an unfamiliar codebase, and `code-review` for review output. Accessibility, motion, and visual-direction summaries here are applied summaries pending `accessibility-audit`, `interaction-design`, and `interface-design`.
