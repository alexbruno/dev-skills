# Mobile Web

Catalog for the phone-specific defects that make a web interface feel embedded rather than native: hover that sticks after a tap, a gray flash instead of press feedback, the wrong viewport height, a page that zooms into an input, a submit button hidden under the software keyboard, overscroll hijacking a sheet. Read it at the phone-behavior pass, after setup detection has established the project's browser support policy. Each entry is symptom, cause, and fix, and each fix is scoped to the surface whose behavior it changes: a declaration on the root element rewrites every screen, so apply it there only when every screen is the intent. Almost every fix here is a media query, a meta value, or one CSS declaration; reaching for script to detect a device is usually the defect, not the cure.

## Symptom Index

| Symptom | Cause | Fix |
|---|---|---|
| Hover state stays applied after a tap | Touch has no hover, so the browser fakes one and leaves it until the next tap elsewhere | Gate hover styles behind a capability query |
| Translucent flash over tapped controls | The browser's tap highlight painting over the designed press feedback | Remove the highlight only where real press feedback replaces it |
| Full-height layout overflows or bottom bar hides under browser chrome | `100vh` measures the largest viewport, chrome collapsed | `100dvh` for app shells, `100svh` for stable first screens |
| Page zooms in when an input gains focus and stays zoomed | Input font size below 16px on a mobile browser that auto-zooms small fields | Raise the input font size; never disable zoom |
| Submit button or error sits under the software keyboard | The browser scrolls the field into view, not the button below it | Resize-aware viewport plus a measured reveal after scrolling settles |
| Tap feels delayed | Double-tap zoom detection, and feedback bound to release instead of press | `touch-action: manipulation` and feedback on pointer-down |
| Pull-to-refresh or page bounce hijacks an inner scroller | Overscroll chaining from the surface to the page | `overscroll-behavior` scoped to the surface that needs it |
| Content stops short of the notch or home indicator, or slides under them | Page letterboxed inside the safe area, or full-bleed without insets | `viewport-fit=cover` plus `env(safe-area-inset-*)` padding |
| Long-press selects a button label or opens a callout | Control text treated as selectable content | `user-select: none` on controls only, never on content |
| Horizontal carousel drags the page vertically | The browser cannot tell which axis the gesture owns | Native scroll with scroll snap, or `touch-action` naming the owned axis |
| Browser chrome color clashes with the page top | One `theme-color` serving both color schemes | One value per scheme, matching the top of the page |
| Correct in emulation, wrong on a phone | None of these behaviors reproduce in device emulation | Verify on real hardware, or report mobile behavior as not verified |

## 1. Capability Queries, Not Device Sniffing

Ask the platform what the current input can do; never infer it from a user-agent string, a device name, or a narrow width.

- `(hover: hover)` means the primary input can hover; `(pointer: fine)` means it is precise, like a mouse or trackpad. `(pointer: coarse)` means a finger is primary. Width says nothing about any of them: a narrow window on a desktop still has a mouse, and a wide tablet may have only touch.
- Touch and mouse are not exclusive. Tablets gain trackpads, laptops gain touchscreens, phones gain mice. Gate each behavior by the capability it needs and let both input paths work at once, instead of branching the whole interface into a touch mode and a mouse mode.
- The same rule covers the rest of the platform surface: viewport units and `env()` insets report the actual chrome and safe areas, `prefers-reduced-motion` and `prefers-color-scheme` report user preference, and forced-colors reporting covers high-contrast settings. A script media query is for behavior decisions; layout belongs in CSS queries so the first paint is already the right shape, as [interface-rules.md](interface-rules.md) states for hydration safety.
- If the project's CSS tooling generates hover variants, confirm what they compile to before trusting them. A variant that emits a bare `:hover` rule has not gated anything, whatever it is called.

## 2. Sticky Hover and Press Feedback

- Every hover style lives behind both conditions, because each excludes a different false positive: `(hover: hover)` alone still matches some coarse-pointer devices that claim hover, and `(pointer: fine)` alone says nothing about whether hovering is possible.

```css
@media (hover: hover) and (pointer: fine) {
  .button:hover {
    background: var(--surface-hover);
  }
}
```

- Touch users still need feedback, delivered through `:active` and pointer-down rather than hover. Press feedback lands the instant the finger lands, not on release or click; a control that answers only when the finger leaves reads as lag even when the delay is zero. Keep the transition short, in the range of 100ms to 160ms with an ease-out curve, and animate `transform` and `opacity` so neighbors never move.
- The tap highlight and press feedback are a pair. Mobile browsers paint a translucent highlight over tapped elements, which fights any designed pressed state, so set `-webkit-tap-highlight-color: transparent` on controls that carry their own `:active` style. Removing the highlight from a control with no pressed state removes its only feedback. The property inherits, so setting it on the root silences every link and button in the product; that is a deliberate product-wide decision, not a side effect of fixing one card.
- An action revealed on hover is also revealed on keyboard focus and visible by default where hover does not exist, per [interface-rules.md](interface-rules.md). On a phone there is no hover to discover it with.

## 3. Viewport Units

- `100vh` is the large viewport: the height with browser chrome collapsed. On load, with the address bar visible, a `100vh` element overflows by roughly the bar's height, and anything pinned to its bottom sits hidden under the chrome.
- `100dvh` tracks the visible area as chrome shows and hides. It fits app shells, drawers, and full-screen overlays that should follow the chrome. The cost is that it resizes mid-scroll, so content sized with it recomputes while the user is reading; on a scrolling document that resize is a layout shift, and [layout-stability.md](layout-stability.md) covers the consequence.
- `100svh` is the small, stable viewport: the height with chrome fully shown. It fits heroes and first screens, which then never overflow and never resize while scrolling. `100lvh` is the old large behavior and is rarely the intent.
- Full width is `100%`, never `100vw`, which includes the scrollbar's width and pushes content sideways into horizontal overflow.
- A fallback declaration line ahead of the dynamic unit, such as `height: 100vh` before `height: 100dvh`, is owed only when the project's support policy includes engines without the newer units. Verify support at use time against that policy instead of copying a fallback out of habit.
- Prevent automatic text inflation when the phone rotates to landscape with `-webkit-text-size-adjust: 100%` on the root, so type sizes stay the ones the layout was built against.

## 4. Input Zoom, Fixed at the Cause

- A major mobile browser zooms the page when focus lands on a field whose font size is under 16px, and does not zoom back out on blur, leaving the user in a cropped, drifted layout. The fix is the font size, at 16px or `1rem` at the default root size, on `input`, `textarea`, and `select`.
- Where the design calls for smaller field text on desktop, raise it only where the zoom exists: inside `@media (pointer: coarse)`, fields get the 16px minimum and desktop keeps its size.
- Never answer this with `user-scalable=no` or `maximum-scale=1`. Disabling zoom takes magnification away from every user to hide a font-size defect, and zoom is never disabled in this skill.
- While in the fields, give the software keyboard the right shape: correct `type`, `inputmode` for numeric and decimal entry, `enterkeyhint` so the return key names its action, and autocapitalize and autocorrect off where they corrupt codes and usernames. The full form contract lives in [native-components-and-forms.md](native-components-and-forms.md).

## 5. Software Keyboard Overlap

Focus scrolling brings the field itself into view; it makes no promise about the submit control below it or an error that appears after a failed submit, either of which the keyboard can still cover.

- Declare `interactive-widget=resizes-content` in the viewport meta where the support policy allows it, so the keyboard shrinks the layout viewport and dynamic-unit sizing and bottom-pinned elements react. It does not solve the covered-button case by itself, and engines without it need the measured approach below to stand on its own.
- Reveal after settling, not on focus. Measure only once the opening animation has settled, and measure again if a validation error then appears, waiting each time for window and `visualViewport` scroll and resize events to quiet down; on some engines the visual viewport offset keeps moving after the page offset stops. Measure how much of the submit control the keyboard still covers and how much room exists above the field, then scroll by the smaller of the two, leaving a small gap above the keyboard, up to about 12px, shrinking the gap when field and button only just fit. If the covered amount exceeds the room above the field, scrolling cannot show both; prioritize the field and its error and let the user scroll.
- A short page can run out of scroll room entirely. An empty, aria-hidden spacer at the end of the content, kept in normal flow and prevented from shrinking, extends the document by the covered height so the reveal has somewhere to scroll to. Clear its height when the keyboard closes or the form unmounts.
- Inside a sheet or dialog, measure, pad, and scroll that surface's own content region, not the page behind it. Never pull the view back on every scroll event; once the user is scrolling deliberately, the page is theirs.
- Watch the blur and refocus cycle on validation. A submit tap that blurs the field, followed by validation refocusing it, makes the keyboard close and reopen in a flicker. For a touch press on submit while a field is focused, preventing the default on the subsequent mouse event keeps focus and keyboard in place while preserving click, form submission, and keyboard navigation. When a completed form stays mounted after success, dismiss the keyboard deliberately by blurring, instead of leaving it covering the result.

## 6. Tap Delay and `touch-action`

- Two causes stack into perceived lag. The first is the wait while the browser decides whether a tap is the first half of a double-tap zoom. A device-width viewport removes that wait in most modern cases but not all, so declare `touch-action: manipulation` on buttons, links, and other tappable elements: it tells the browser the element never double-tap-zooms, and the click fires immediately.
- The second cause is feedback timing, covered in section 2: `:active` styling and `pointerdown` handling answer on press, where click answers on release.
- `touch-action` values name what the browser may still do with a gesture, not what the element does. That reading matters in section 10, where the wrong value either steals scrolling from the page or leaves a custom gesture fighting the browser.

## 7. Overscroll, Scoped to the Surface

- An inner scroller that reaches its end chains the gesture to the page behind it: a sheet's content scrolls the document, a list's end triggers pull-to-refresh. `overscroll-behavior: contain` on the inner surface, sheet content, modal body, sidebar, chat list, stops the chaining while keeping the surface's own bounce.
- The page itself keeps its default overscroll unless pull-to-refresh or whole-page rubber-banding is the specific problem being solved, such as an app shell with its own scroll containers, a draggable drawer, or a canvas. People use pull-to-refresh on documents; removing it while adding an unrelated feature is a regression wearing a fix's clothes. Where page-level suppression is justified, `overscroll-behavior: none` on the root is the declaration, and hybrid devices deserve a check, because the primary-pointer query describes one input and the suppression also affects scroll chaining and native swipe navigation.
- Never stop overscroll with a `touchmove` handler calling `preventDefault()`. It blocks scrolling wholesale and forces a non-passive listener that costs frames on every touch.

## 8. Safe Areas

- By default the browser letterboxes the page inside the safe area, painting the notch, camera cutout, and home-indicator zones with the page background. Full-bleed layout is two steps that only work together: `viewport-fit=cover` in the viewport meta lets the page paint edge to edge, and `env(safe-area-inset-top)`, `-bottom`, `-left`, and `-right` report the insets to pad content back out of the hardware zones. Without the meta value, every inset reports `0px`.
- The elements that need the padding are fixed and edge-anchored chrome: headers, bottom bars, sheets, toasts. Ordinary page content usually inherits safety from the header's padding and needs nothing.
- Count each inset once. The inset adds to the element's height, so either the bar's own height lives on an inner row and the inset pads the outer box, or the total is declared as one calculation with border-box sizing, and the same total is reserved at the end of the page so content is not hidden behind the bar. Double-counting leaves a dead band; not reserving leaves the last row covered.
- Give the inset a fallback inside calculations, `env(safe-area-inset-bottom, 0px)`, so the declaration stays valid where the value is unavailable. A sheet's bottom padding is its design padding plus the inset, not the inset replacing it.

## 9. Text Selection on Controls

- A long-press on a button selects its label, and on a link or image used as a control it opens a copy and share callout. Native controls do neither. Controls get `user-select: none`, with the prefixed form where an engine still requires it, and `-webkit-touch-callout: none` where the callout is the problem: buttons, tabs, chips, drag handles, and anything whose text is a label rather than content.
- Content stays selectable, always. Addresses, error messages, order numbers, and body text are things users copy. `user-select: none` on the root or body is a defect, and dragging disables selection on the dragged surface only, for the duration of the drag.

## 10. Carousel Axis and Scroll Snap

- A horizontal swipe on a carousel is ambiguous until the browser decides whether the gesture scrolls the page or the track, and a wrong guess jitters the page while the carousel moves. Prefer native scrolling: a track with `overflow-x: auto`, `scroll-snap-type` on the track, and `scroll-snap-align` on each slide gets the platform's own physics, momentum, and accessibility behavior, and no axis declaration is needed. Mandatory snapping suits full-slide carousels; proximity suits free-scrolling rails where resting between items is acceptable.
- Where a custom gesture surface owns an axis instead, `touch-action` declares the split. On a horizontally handled surface, `pan-y` leaves vertical panning to the browser. On a vertically handled surface such as a sheet handle, `pan-x` leaves horizontal panning to the browser. `touch-action: none` means the element handles every axis and belongs only on elements that truly do, a drag handle or slider; on anything the user must scroll past, it traps the page.
- Contain horizontal overscroll on the track so reaching the last slide does not chain into page navigation gestures.
- A carousel is operable without the swipe: previous and next controls, keyboard reachability of slides, and no content that exists only off-screen to the side. Gesture-only actions always carry a tap, click, and keyboard alternative.

## 11. Browser Chrome Theming

- Browser chrome coloring comes from `theme-color`, and a single value cannot suit both color schemes, so declare one per scheme with a media condition, each matching the background at the very top of the page, the header's color, not a brand color from elsewhere on the page.

```html
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#101418">
```

- Pair it with the `color-scheme` declaration on the root so native controls and scrollbars match the same scheme; the mechanics live in [interface-rules.md](interface-rules.md).
- Where the product switches theme by a class or setting rather than following the operating system, the media-conditioned values no longer describe the page; update the meta value when the theme toggles so chrome and page stay in agreement.
- Where the project is already installable as an app, its manifest theme and background colors carry the same values, so the launch screen, status bar, and first paint agree instead of flashing through three colors.

## 12. Verification on Hardware

Emulation verifies none of this. Sticky hover, the tap highlight, address-bar effects on viewport units, input zoom, tap delay, overscroll behavior, safe areas, and the software keyboard are real-device behaviors, and a desktop browser's device toolbar reproduces the dimensions without the behavior. An emulator or simulator is a step up for layout and still misses touch feel.

- Verify on a real phone, ideally one a few years old rather than the newest hardware available, with the keyboard open, in landscape at least once, and in the installed form if that is a target, since standalone display changes viewport, safe areas, and chrome behavior.
- Reaching the device is an approval-gated step. Exposing a development server beyond localhost, for example binding it to all interfaces so a phone on the local network can open it, happens only with explicit user approval, on a trusted local network, and the server stops when testing ends. Prefer the project's documented device-testing route, such as USB forwarding or remote debugging, when one exists.
- Report honestly which fixes were verified from code, which were confirmed on hardware, and which remain unverified. Mobile behavior is never declared fixed from emulation alone; if no device was available, say so plainly.

## Anti-Patterns

| Anti-pattern | Why it hurts | Instead |
|---|---|---|
| User-agent or width sniffing to detect touch | Misreads hybrid devices and every future device | `(hover)` and `(pointer)` capability queries |
| Ungated `:hover` styles | First tap applies hover and leaves it stuck | Hover behind `(hover: hover) and (pointer: fine)` |
| Tap highlight removed with no pressed state | The control gives no feedback at all | Pair highlight removal with `:active` feedback |
| `user-scalable=no` or `maximum-scale=1` | Zoom taken from everyone to hide small field text | Input font size of at least 16px |
| `100vh` for an app shell or bottom-pinned bar | Bottom hides under browser chrome on load | `100dvh` for shells, `100svh` for first screens |
| `100dvh` sizing scrolling document content | Layout resizes mid-scroll as chrome collapses | `100svh` where stability matters |
| Scrolling to the submit button on field focus | The keyboard is still opening; measurements are stale | Reveal after visual viewport events settle |
| Press feedback bound to click only | Response on release reads as lag | `:active` and pointer-down feedback |
| `overscroll-behavior: none` on the page by default | Pull-to-refresh removed from a document that wanted it | `contain` on inner surfaces; page only when it is the problem |
| `touchmove` with `preventDefault()` to stop bounce | Blocks scrolling and forces a non-passive listener | `overscroll-behavior` declarations |
| `env(safe-area-inset-*)` without `viewport-fit=cover` | Every inset silently reports zero | Meta value and insets together, counted once |
| `user-select: none` on body or content | Users cannot copy addresses, errors, or numbers | Controls only; content stays selectable |
| `touch-action: none` on a surface users scroll past | The page cannot scroll through it | `pan-x` or `pan-y` naming the browser's axis |
| One `theme-color` for both schemes | Browser chrome clashes in one scheme by construction | One value per scheme, matching the page top |
| Mobile behavior declared fixed from emulation | The defects do not reproduce there | Real hardware, or an explicit not-verified report |
