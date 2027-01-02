# State and Rendering

Rulebook for shaping state so React Native interfaces render correctly and only as often as they must. Read it when deciding where state lives, chasing re-renders, or checking React Compiler interaction. Library names below are recommendations to evaluate against what the project already uses; adding a dependency requires explicit user approval.

## 1. Rendering Correctness First

Two rendering mistakes crash React Native apps outright, so they outrank every performance rule.

- **Strings only inside text components.** A string as a direct child of a view is a runtime error. This includes strings produced by expressions, numbers formatted inline, and stray whitespace or punctuation between elements. Wrap every string in a text component, and design shared components so string children are only accepted by dedicated text parts; see [navigation-and-native-ui.md](navigation-and-native-ui.md).
- **No falsy `&&` conditional rendering.** An expression such as `{count && <Text>{count} items</Text>}` renders the number `0` when the count is zero, and `{name && <Text>{name}</Text>}` renders the empty string when the name is empty; both then crash as text outside a text component. Use a ternary that yields `null` for the hidden branch, coerce explicitly with a boolean conversion when the short form is clearer, or return early when the whole subtree is conditional. Consider a lint rule against leaked conditional rendering, evaluated as a recommendation for user approval, so the pattern is caught mechanically.

## 2. State Holds Ground Truth

State variables, React state and shared values alike, represent facts: whether something is pressed, open, selected, or how far a gesture has progressed. They do not store values that can be computed from those facts.

- Store `pressed` as `0` or `1` and derive scale and opacity by interpolation, instead of storing scale itself. The fact stays inspectable, one fact drives several visuals, and adding a second visual property is another interpolation, not another synchronized variable.
- Store `isExpanded` and derive height or rotation during render, instead of a second state variable kept in sync by an effect. Every stored copy is a chance to drift.
- Keep the fewest state variables that express the screen. Totals, counts, full names, filtered labels, and validity flags are computed from source data during render. Redundant state causes extra renders and stale combinations that no single update fixes.
- Derivation during render is cheap relative to the renders redundant state causes. When a derivation is genuinely expensive, memoize the computation; do not promote its result into state.

## 3. Fallbacks Represent User Intent

When a control has a default from props or server data and the user may override it, model the override separately from the default.

- Initialize the override state as `undefined`, meaning the user has not chosen yet, and compute the effective value with nullish coalescing against the fallback. Until the user interacts, the effective value tracks the fallback reactively, including server refetches; after interaction, the user's choice persists.
- Initializing state from a default prop instead freezes the first value: later prop or server changes are ignored, and user intent is indistinguishable from the default.
- The same shape applies to theme, sort order, selected tab, and any setting with a server or parent default.

## 4. Functional Updaters for Dependent Updates

When the next state depends on the current state, use the functional updater form so the update reads the latest value instead of a possibly stale closure.

- Increment with an updater that receives the previous value, not by reading the state variable inside a callback.
- For object state updated from layout or measurement callbacks, compare inside the updater and return the previous object unchanged when nothing differs; returning the identical reference skips the render. This is the correct pattern for measured size state; see [navigation-and-native-ui.md](navigation-and-native-ui.md).
- For primitive state, set the primitive directly; the framework already skips renders when the value is unchanged, so wrapping primitives in comparison updaters adds noise without benefit. The updater still matters when the new primitive is computed from the old one.
- Callbacks handed to list items follow the same discipline: one stable handler at the list root receiving an identifier, per [list-performance.md](list-performance.md), instead of closures capturing row data.

## 5. Scroll Position Is Never State

Scroll events fire at frame rate. Storing the offset in state re-renders the screen on every frame of every scroll, which is a reliable way to manufacture jank.

- For scroll-driven animation, write the offset into a shared value from an animated scroll handler on the UI thread, and consume it in animated styles. React renders nothing while scrolling.
- For non-reactive needs, such as remembering position for later restoration or analytics at rest, write into a ref from the scroll handler.
- Throttle scroll events to frame cadence, around 16 milliseconds, when a handler must run; higher throttling costs precision, lower wastes work. Prefer the animated handler, which avoids the JavaScript thread entirely.
- The same rule covers gesture position, drag progress, and any other per-frame value: shared values for animation, refs for bookkeeping, state only for discrete changes a render must reflect.

## 6. Re-render Discipline

- Narrow subscriptions. A component should re-render when the specific value it displays changes, not when any part of a broad context or store changes. When the project uses a selector-based store such as Zustand, select the smallest slice, ideally a primitive or a boolean such as membership in a set, inside the component that needs it. Broad context reads in list items are especially costly; see [list-performance.md](list-performance.md).
- Pass primitives and stable references down. Fresh object and array props defeat memoization even when contents are equal; hoist static objects, memoize derived collections, and keep item identity stable across renders.
- Move state down to the smallest component that needs it. State lifted to a screen root re-renders the screen; state kept in a leaf re-renders the leaf. Lift only when siblings genuinely share the value.
- Effects synchronize with external systems; they are not a tool for deriving state from other state. An effect that copies one state variable into another is a sign the second variable should be a derivation.

## 7. React Compiler Interaction

Apply this section only when setup detection shows the React Compiler is enabled in the project. When it is not enabled, manual memoization discipline in [list-performance.md](list-performance.md) carries the load.

- With the compiler enabled, automatic memoization handles most component and callback stability, so manual memo and callback wrappers become less critical. Stable data identity, primitive props, and narrow subscriptions still matter, because recycling and subscription granularity are not memoization problems.
- Destructure functions from hooks and props early in render scope, and call the destructured functions. Dotting into an object to call its method keys the compiler cache on the whole object, which changes identity more often than the function does, and breaks the memoization the compiler would otherwise provide.
- Access shared values through `.get()` and `.set()`, including functional updates through `set`, rather than reading and writing the `.value` property. Direct property access is the form the compiler cannot track, and it can opt code out of compilation. The same access form is required discipline in gesture code; see [animation-and-gestures.md](animation-and-gestures.md).
- Keep render pure: no shared-value reads or writes, no ref mutation, and no side effects during render. The compiler assumes purity, and violations surface as stale or replayed behavior rather than clear errors.

## Anti-Patterns

| Anti-pattern | Why it hurts | Instead |
|---|---|---|
| String child of a view | Runtime crash | Text component around every string |
| `{value && <Component />}` with possibly falsy value | Renders `0` or empty string and crashes | Ternary with `null`, explicit boolean, or early return |
| Storing derived totals, labels, or visual values | Drift, extra renders, stale combinations | Derive during render or by interpolation |
| Effect copying one state variable into another | Synchronization bugs by construction | One source of truth plus derivation |
| State initialized from a default prop | Freezes the first default; ignores later updates | `undefined` override with nullish fallback |
| Reading state in a callback to compute the next state | Stale closures | Functional updater |
| Scroll or gesture position in state | A render per frame | Shared value or ref |
| Broad context or store reads in many components | Unrelated updates re-render everything | Narrow selectors, state kept low |
| Fresh object props each render | Memoization never holds | Primitives, hoisted or memoized references |
| Dotting into objects for functions under the compiler | Cache keyed on unstable object identity | Destructure functions early |
| Shared-value property access under the compiler | Untrackable access, possible opt-out | `.get()` and `.set()` form |
