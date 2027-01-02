---
name: react-native-development
description: >-
  Build and fix React Native interfaces that render correctly, scroll smoothly, and feel native: rendering correctness, virtualized lists, native navigation, state architecture, gestures, and animation. Use when implementing or reviewing React Native screens, lists, navigation, or native UI, or when an app stutters or feels non-native. Do not use for web interfaces, backend code, or visual direction.
---

# React Native Development

Build and fix React Native interfaces that render correctly, scroll smoothly, and feel native on device. This skill owns rendering correctness, virtualized list performance, native navigation choices, state architecture as it affects rendering, gesture and animation implementation on the UI thread, and native-feeling UI patterns such as safe areas, press feedback, native modals and menus, and image handling in lists. The core is neutral React Native; Expo-specific mechanisms live in [resources/expo.md](resources/expo.md) and are reached only through the setup-detection step below.

## When to Use / When Not to Use

- **Use when**: implementing or reviewing React Native screens, lists, navigation, gestures, animation, or native UI patterns; diagnosing stutter, dropped frames, excess re-renders, or an interface that feels like a web page in a shell.
- **Do not use for**: visual direction, which belongs to `interface-design`; behavior specification beyond what implementation needs, which belongs to `interaction-design`; accessibility auditing, which belongs to `accessibility-audit`; backend code; or release operations, which belong to `operational-runbooks`.
- Motion decision theory is applied here at implementation level only. The frequency and purpose summary in [resources/animation-and-gestures.md](resources/animation-and-gestures.md) is a summary until `interaction-design` holds the canonical treatment.

## Core Rules

- **Text lives in text components.** A string rendered as a direct child of a view crashes at runtime; every string belongs inside a text component.
- **No falsy `&&` rendering.** When the left side can be `0` or an empty string, the falsy value itself renders and crashes. Use a ternary that yields `null`, an explicit boolean coercion, or an early return.
- **Virtualize every scrollable list**, even a short one, and keep items lightweight: memoized items, primitive props, stable callbacks hoisted to the list root, and no inline objects created in `renderItem`.
- **Never track scroll position in React state.** Scroll events fire per frame; state turns each one into a render. Use a shared value for animation or a ref for non-reactive tracking.
- **Prefer native navigation and native chrome.** Native stack and tab navigators, native modals, and native menus beat JavaScript imitations on performance, gestures, safe areas, and platform accessibility.
- **State holds ground truth, not derived visuals.** Store facts such as pressed, open, or progress; compute totals, labels, scale, and opacity from them during render or by interpolation instead of storing copies that can drift.
- **Animate only `transform` and `opacity`** unless a documented exception applies. Layout properties force a layout pass on every frame.
- **Gesture and scroll work stays on the UI thread.** Shared values and worklets carry per-frame work; React state never updates per frame, and callbacks hop back to the JavaScript thread only at discrete moments such as release or commit.
- **Feedback lands on press-in**, with touch targets of at least 44 by 44 points on iOS and 48 by 48 density-independent pixels on Android; grow the hit area, not necessarily the visual.
- **Reduced motion ships with the animation**, not as a follow-up: keep opacity and color changes that explain a state change, drop translation, scale, parallax, and overshoot.

## Workflow

1. **Detect the actual setup before applying any rule.** Read the project manifests and configuration to establish whether the project uses Expo or bare React Native, which navigation, animation, gesture, list, and state libraries are already present, whether the React Compiler is enabled, and which devices and OS versions must be supported. If the project uses Expo, read [resources/expo.md](resources/expo.md) before choosing mechanisms. If the codebase or stack is unfamiliar, apply `unfamiliar-stack-onboarding` first: learn the local idiom and prove a working slice before abstracting. Never assume a library, compiler, or device floor that the project does not declare.
2. **State the slice and its evidence.** Work in small, verified increments per `incremental-implementation`, and apply the KISS-first doctrine in `code-simplification`: KISS is the master philosophy, SOLID is a contextual heuristic for object-oriented design, and KISS/YAGNI win ties. Name what will be observed on device when the slice is done.
3. **Shape state before building screens.** Read [resources/state-and-rendering.md](resources/state-and-rendering.md) when deciding where state lives, chasing re-renders, or checking React Compiler interaction. Derive instead of storing, and keep scroll position out of state.
4. **Structure screens and chrome natively.** Read [resources/navigation-and-native-ui.md](resources/navigation-and-native-ui.md) when choosing navigators, headers, tabs, modals, menus, safe-area handling, pressables, or the shape of shared components.
5. **Build or fix lists as a performance surface.** Read [resources/list-performance.md](resources/list-performance.md) before writing or optimizing any list, feed, grid, or long scrollable collection, including its images.
6. **Add or fix motion through the gate.** Read [resources/animation-and-gestures.md](resources/animation-and-gestures.md) before animating anything: decide whether it should animate at all, name its purpose, pick the cheapest tool that works, then implement on the UI thread with reduced motion included.
7. **Diagnose before patching.** For stutter, crashes, or wrong rendering, apply `systematic-debugging`: reproduce, isolate, and prove the root cause before changing code. A frame problem is usually a thread, state, or item-weight problem, not a missing animation value.
8. **Verify on device, then report evidence.** Follow `verification-and-testing`: fresh evidence after the final edit, with command, observed result, and what was not verified stated plainly. Feel, gesture tracking, and haptic timing are verified on hardware, ideally a release build on the slowest supported device.

## Output / Verification

Done means all of the following, with evidence rather than assertion:

- The change renders without text-component or falsy-render crashes, including empty, zero, and loading states.
- Lists scroll without visible blank areas or stutter on the slowest supported device, with items that do not re-render wholesale on unrelated updates.
- Navigation, modals, and menus use native primitives where the platform offers them, and safe areas, keyboard, and content insets behave with content scrolling under translucent chrome where intended.
- Press feedback is immediate, touch targets meet platform minimums, and every animation respects reduced motion.
- Typecheck, lint, and tests pass, and the report names the device, build type, and OS version used for feel checks, plus anything that could not be verified.

A passing typecheck alone is not done. If no device was available, say so and mark feel and performance as not verified instead of claiming them.

## Guardrails / Anti-Patterns

- Never add a package, regenerate native projects, or change native configuration without explicit user approval for that specific change. A library named in this skill is a recommendation to evaluate against what the project already has, never an instruction to adopt it.
- Never judge feel from a simulator alone, and never from a flagship device in a development build when the supported floor is older hardware.
- Do not rebuild in JavaScript what the platform already provides: stack and tab navigation, form-sheet modals, context and dropdown menus, pull-to-refresh, and large-title headers.
- Do not animate tab switches between peer screens, keyboard appearance, or other actions repeated dozens of times a day; frequency is a reason to remove motion, not to polish it.
- Do not store derived values in state, sync copies with effects, or read and write shared values during render.
- Do not hand-roll a bottom sheet, drawer gesture, or image lightbox when a native primitive or an already-present library covers it; gesture correctness is a large edge-case surface.
- Keep monorepo and font concerns at checklist depth until a project proves it needs more: native dependencies must be declared in the app package so autolinking finds them, one exact version of each dependency across packages, and fonts embedded at build time where the platform route allows it. The checklist lives in [resources/navigation-and-native-ui.md](resources/navigation-and-native-ui.md).

## References

- [resources/list-performance.md](resources/list-performance.md): virtualizer choice, item memoization, stable callbacks, heterogeneous item types, and image sizing in lists.
- [resources/navigation-and-native-ui.md](resources/navigation-and-native-ui.md): native navigators, safe areas and insets, pressables, native modals and menus, measurement, image components, and compound-component shape.
- [resources/animation-and-gestures.md](resources/animation-and-gestures.md): the animate-or-not gate, tool choice, properties, spring and timing values, velocity handoff, interruptibility, press feedback, haptics, and reduced motion.
- [resources/state-and-rendering.md](resources/state-and-rendering.md): ground-truth state, deriving instead of storing, functional updaters, first-render fallbacks, scroll position, and React Compiler notes.
- [resources/expo.md](resources/expo.md): Expo-only mechanisms, read only when setup detection shows the project uses Expo.
- Canonical concepts: `code-simplification` for KISS-first doctrine, `incremental-implementation` for slice discipline, `verification-and-testing` for evidence standards, `systematic-debugging` for root-cause work, and `unfamiliar-stack-onboarding` for entering an unfamiliar codebase.
