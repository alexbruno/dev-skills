# Navigation and Native UI

Rulebook for structuring screens and chrome so the interface behaves like the platform instead of imitating it. Read it when choosing navigators, headers, tabs, modals, menus, safe-area handling, pressables, or the shape of shared components. Library names below are recommendations to evaluate against what the project already uses; adding a dependency or changing native configuration requires explicit user approval.

## 1. Native Navigators Over JavaScript Imitations

Use navigators backed by platform primitives: a native stack built on the iOS navigation controller and Android fragments, and native bottom tabs built on the platform tab bar. JavaScript-drawn stacks and tab bars reimplement transitions, gestures, safe areas, scroll-to-top behavior, and accessibility, and each reimplementation is a place to feel non-native.

- For stacks, prefer a native-stack navigator, for example the native stack from React Navigation, over its JavaScript stack counterpart.
- For tabs, prefer a native tab bar implementation, for example a native bottom-tabs package, over a JavaScript tab bar when native feel matters. Evaluate options against the project's navigation library and platform support before recommending one.
- Tabs are peers, not a hierarchy. Never slide between tab screens; a slide implies depth that does not exist and taxes an action repeated dozens of times a day. Use no transition, or the platform default.
- Configure headers through native options, such as title, large-title behavior, and a native search bar, instead of rendering a custom header component. Native headers bring blur, safe-area handling, and platform typography with them. Reach for a custom header only when the design genuinely cannot be expressed natively, and accept the safe-area and scroll-edge work that comes with it.
- Screen-to-screen transitions belong to the navigator. Do not hand-roll push, pop, or modal presentation animations in JavaScript.

## 2. Safe Areas and Content Insets

Paint edge to edge and inset content, rather than letterboxing the interface inside the safe area.

- On a screen's root scroll view, let the platform adjust insets automatically, for example with `contentInsetAdjustmentBehavior="automatic"` on iOS, so content scrolls under the status bar, navigation bar, and translucent tab bar with correct resting positions. Wrapping everything in a safe-area view or adding manual top padding from inset values blocks that behavior and creates layout shifts.
- Use `contentInset` for scroll space that changes over time, such as keyboard height, a floating toolbar, or dynamic header overlap. Changing insets adjusts the scrollable area without re-laying-out content; changing container padding re-runs layout. Pair `scrollIndicatorInsets` with the same values so the indicator stays aligned. Static spacing that never changes can stay as padding.
- Reserve bottom inset space for the home indicator and tab bar in sheets, footers, and floating actions, so controls are never under system chrome. Count each inset once; double-counting shows up as mysterious extra space.
- Test with the keyboard open, in landscape, and at large text sizes. Safe-area mistakes hide at default settings and appear exactly where users with accessibility settings live.

## 3. Pressables and Touch Targets

- Use `Pressable` instead of the legacy touchable components. It exposes pressed state for styling, hit slop, and press retention in one modern API. Inside scrollable lists, the gesture-handler pressable coordinates better with scrolling when the project already uses that library and its scroll components.
- Feedback belongs on press-in, not on release. A control that only reacts when the finger lifts feels dead even at zero latency. Scale to about `0.97` or shift opacity or background within 100 to 150 milliseconds; see [animation-and-gestures.md](animation-and-gestures.md) for values.
- Minimum touch target is 44 by 44 points on iOS and 48 by 48 density-independent pixels on Android. When the visual is smaller, extend the hit area with `hitSlop` instead of growing the visual.
- Set a press retention offset so a finger drifting a few points does not cancel a press the user meant, and allow cancel-by-dragging-away for destructive or committing actions.
- Android ripple belongs in interfaces styled after Material Design. In a custom-designed interface, the same press scale on both platforms usually reads as more coherent than a ripple on one platform only. Decide once per project and apply it consistently.

## 4. Native Modals, Sheets, and Menus

Prefer platform presentation primitives over JavaScript reconstructions.

- Present sheets and modals with native presentation, such as a form-sheet presentation style on the native modal or the navigation library's native form sheet with allowed detents. Native sheets bring swipe-to-dismiss, detents, keyboard avoidance, focus handling, and accessibility without custom gesture code.
- A JavaScript bottom sheet is justified only when the interaction truly exceeds native detents, for example a persistent mini-player that expands. That choice buys a large gesture and accessibility surface; name the reason before recommending it, and prefer a maintained library over hand-rolled gesture code, subject to user approval.
- Context menus and dropdown menus should be native menus where the platform offers them, with destructive actions marked destructive and checkable items showing their state. Evaluate a cross-platform native-menu library as a recommendation if the project lacks one. A custom absolutely-positioned menu has to re-earn dismissal, anchoring, accessibility, and platform appearance, and usually does not.
- Image lightboxes with pinch-to-zoom, double-tap zoom, and pan-to-close are similarly hard to hand-roll well. Prefer a native-feeling gallery component, evaluated as a recommendation, over a custom modal with scale state.
- Dismissal follows the entrance path: a sheet that rises from the bottom dismisses downward, a panel that slides from the right dismisses rightward. Symmetric paths make gestures discoverable without instruction.

## 5. Measuring Views

Measure synchronously for the first frame and observe changes after that.

- Read initial size in a layout effect from the view reference, using the synchronous bounding-rect measurement where the React Native version supports it, so the first painted frame already has correct dimensions instead of flashing a default.
- Keep size current with `onLayout` for rotation, text scaling, and content changes.
- Store measured size with a functional updater that returns the previous value when dimensions are unchanged, so layout callbacks do not trigger redundant renders. Never read the state variable directly inside the callback to decide; that reads a stale closure. See [state-and-rendering.md](state-and-rendering.md).
- Never animate to a hardcoded height measured at default text size. Text scaling changes heights; measure, or animate a transform instead.

## 6. Images Outside Lists

- Use an image component with memory and disk caching, placeholders while loading, content-fit control, and priority hints for hero images. Evaluate a dedicated caching image component as a recommendation if the project only has the built-in one; adopting it needs user approval. In lists, follow [list-performance.md](list-performance.md) for sizing and recycling keys.
- Show a placeholder that reserves the final layout space, such as a blurred thumbnail hash or a neutral block with the same aspect ratio, so content does not jump when the image arrives.
- Fade images in briefly, around 200 milliseconds, only when they load after the screen settles; an image already cached should appear without ceremony.

## 7. Styling and Component Shape

- Keep styles in a stylesheet or the project's established styling system, with static styles hoisted out of render. Use `gap` for spacing between siblings and `padding` for space inside a container, instead of margins sprinkled on children.
- Pair `borderRadius` with a continuous border curve where supported for smoother, platform-consistent corners.
- Prefer built-in gradient and shadow style support where the React Native version provides it, for example CSS-style `boxShadow` strings, over adding a library for a single effect. Any library addition is a recommendation for user approval.
- Build shared components as compound components with explicit parts, such as a button with separate text and icon parts, instead of polymorphic children that accept either a string or elements. A component that accepts a string child must be a dedicated text component, because strings only render inside text components. Explicit parts make usage unambiguous and keep text styling where it belongs.
- Re-export third-party primitives through the project's design-system folder when one exists, so app code imports from one place and a library swap touches one folder. Start with plain re-exports; customize later without changing call sites.
- Build hierarchy with weight and color before multiplying font sizes. A restrained type scale with semibold and muted variants usually reads cleaner than a new size per element, and it survives text scaling better.

## 8. Monorepo and Font Checklist

Checklist depth only; deepen when a project proves it needs more.

- In a monorepo, every package with native code must also be declared in the app package, because autolinking scans the app package's dependencies. A native dependency present only in a shared package will not be linked.
- Keep one exact version of each dependency across packages. Ranges that resolve differently per package cause duplicate code and runtime conflicts; enforce single versions with the package manager's override or resolution feature, and consider a version-consistency tool only as a recommendation for user approval.
- Embed custom fonts at build time through the platform's native route where available, so text renders in the right face at launch with no asynchronous loading state or flash of fallback font. Changing font configuration is a native configuration change and needs explicit user approval.

## Anti-Patterns

| Anti-pattern | Why it hurts | Instead |
|---|---|---|
| JavaScript stack or tab bar imitating the platform | Transitions, gestures, and accessibility drift from native behavior | Native stack and native tabs |
| Sliding transition between peer tabs | Implies hierarchy and taxes a frequent action | No transition or platform default |
| Custom header component by default | Loses native blur, large titles, search, and safe areas | Native header options |
| Safe-area wrapper or manual inset padding on root scroll views | Blocks scroll-under-chrome and shifts layout | Automatic content inset adjustment |
| Padding changes for keyboard or toolbar overlap | Forces layout recalculation while scrolling | `contentInset` with matching indicator insets |
| Legacy touchables, feedback on release only | Feels dead; smaller API surface | `Pressable` with press-in feedback |
| Hand-rolled sheet, menu, or lightbox | Gesture and accessibility edge cases multiply | Native presentation and menus; maintained library as approved recommendation |
| Polymorphic children accepting strings | Ambiguous API and text-component crashes | Compound components with a dedicated text part |
| Native dependency only in a shared monorepo package | Autolinking misses it; native code absent at runtime | Declare it in the app package too |
