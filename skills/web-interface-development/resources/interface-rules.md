# Interface Rules

Rulebook for building and reviewing web markup so the interface is semantic, labeled, keyboard-reachable, and stable under real content. Read it when writing or reviewing pages, components, or forms; the closing review pass list turns the same rules into a checklist for a review task. Accessibility material here is a build-default summary until `accessibility-audit` holds the canonical treatment, motion material is an applied summary until `interaction-design` does, and visual-direction material stops at mechanics until `interface-design` does. Library and polyfill names are recommendations to evaluate against what the project already uses; adopting one requires explicit user approval naming what and where.

## 1. Semantic Structure Before ARIA

Use the element that already carries the behavior, and add ARIA only for the gap the platform leaves.

- A `button` performs an action, an `a` with `href` navigates, a `label` names its control, a `table` holds tabular data, and landmarks (`header`, `nav`, `main`, `footer`) frame the page. A clickable `div` or `span` reimplements focus, keyboard activation, and role by hand and usually gets at least one of them wrong.
- Headings form an outline: one `h1` for the page, levels nested without skipping for visual size. Size is a style decision; level is structure. Include a skip link to the main content on pages with repeated navigation.
- Anchor targets get `scroll-margin-top`, and the scroll container gets `scroll-padding`, at least the height of any sticky chrome, so a jumped-to heading or a focused control never lands hidden under a header or footer.
- Meaningful media carries captions, a transcript, or a description as applicable, and media controls work by keyboard. Decorative media is hidden from assistive technology instead of announced as noise.
- Generated CSS content never carries meaning on its own. Labels, state, and instructions live in the DOM; if a decorative glyph would be announced, give the generated content an empty alternative text so it stays silent, and never duplicate text the DOM already provides.

## 2. Labels and Accessible Names

- Every form control has a visible `label` associated by `for`/`id` or by wrapping the control, so the label is clickable and the pair shares one hit target with no dead zone. A placeholder is an example of the expected pattern, never the label.
- An icon-only button gets an accessible name that says what it does to what, so repeated controls in a list are distinguishable. A decorative icon next to visible text is hidden from assistive technology; the visible text is the name, and a second hidden name that disagrees with it is a defect.
- Images carry alternative text that conveys their purpose in context, or an empty `alt` when purely decorative. An image that is the only content of a link or button names that control.
- Async updates a user is waiting on, such as a toast or a validation result, are announced through one polite live region for the page. Making every message its own live region announces unreliably, because a region that appears is not the same as a region that changes.
- Touch targets are at least 24 by 24 CSS pixels, and at least 44 by 44 where the pointer is coarse. Grow the hit area with padding or a pseudo-element when the visual must stay small, and keep extended areas from overlapping neighbors or running off the edge. Links inside a sentence are the exception.

## 3. Focus Visibility and Keyboard Paths

- Style `:focus-visible` so keyboard focus is unmistakable without painting a ring on every mouse click. A 2px solid outline with a 2px to 3px offset is a sound default; whatever replaces the native outline needs at least 3:1 contrast against what surrounds it, in both color schemes and in forced-colors mode.
- Never remove the outline without a replacement of equal prominence. `outline: none` with nothing behind it strands every keyboard user on the page.
- Compound controls use `:focus-within` so the group shows focus state when any part of it is focused, and hover-revealed actions also appear on focus within and stay visible where hover does not exist.
- Sticky headers, footers, and overlays never cover the focused element. Reserve the space with `scroll-padding` on the scroller rather than hoping the browser guesses.
- Every action reachable by pointer is reachable and operable by keyboard, in an order that matches the visual order. Visual reordering that leaves focus order behind is a layout defect, not a styling choice; layout mechanics live in [responsive-css.md](responsive-css.md).
- Autofocus is for a page or dialog whose single primary input is the whole point of arriving, on a device with a keyboard. Elsewhere it steals scroll position, opens the software keyboard uninvited, and skips context a screen reader would have read.

## 4. Images and Media

- Every `img` carries explicit `width` and `height` so the browser derives the aspect ratio before a byte arrives and nothing below it jumps. The same reservation applies to video, embeds, and avatars; sizing mechanics and the full stability catalog live in [layout-stability.md](layout-stability.md).
- Below-the-fold images load lazily. The one critical image above the fold, at most two, gets high fetch priority and is never lazy; an above-the-fold image hidden in a closed panel or off-screen slide gets low priority instead. Ordinary images get neither attribute and keep the browser heuristic.
- Prefer a muted, looping, inline video over an animated image format when motion is decorative, provide a still alternative, and stop the loop under reduced motion. Autoplaying motion that runs alongside other content needs a way to pause, stop, or hide it.

## 5. Content Handling and Empty States

- Text containers are built for the longest plausible value, not the demo value: each field gets a deliberate wrap, truncate, or clamp decision, and flex or grid children that must truncate get `min-inline-size: 0` so they are allowed to shrink below their content. The full worst-case pass lives in [worst-case-data.md](worst-case-data.md).
- Empty is a designed state. An empty list, a missing optional field, and a zero count each render something intentional, never a broken shell, an orphaned separator, or a placeholder dash standing in for absent data unless reserving that line is the deliberate choice.
- Numbers that change or align in columns use tabular figures, so a count going from 9 to 10 or a timer ticking does not jitter its neighbors.
- Headings balance their lines and body text avoids a lone word on the last line where the platform supports it, applied to those elements specifically rather than globally, because line-breaking refinement has a layout cost.

## 6. Navigation and URL State

- State a user would share, bookmark, or return to lives in the URL: filters, tabs, pagination, search terms, and expanded panels that identify a view. State that is purely local and transient, such as a hover or a half-typed field, does not.
- Navigation is a real link, so open-in-new-tab, copy-link, and middle-click keep working. Script-driven navigation on a non-link element takes all three away.
- A destructive action asks for confirmation or offers an undo window; it never executes irreversibly on the first tap. The confirmation puts initial focus on the safe choice and does not move existing controls under the pointer when it appears.
- Leaving with unsaved changes warns before navigation, through the platform mechanism or the router guard the project already uses, and only when there is something to lose.

## 7. Dark-Mode Mechanics

Mechanics only; palette and typography decisions belong to `interface-design`.

- Declare the supported schemes on the root element with `color-scheme`, and the matching meta before first render, so native controls, scrollbars, and the initial canvas match the page instead of flashing light. Declaring it only on `body` leaves root surfaces in the wrong scheme.
- Give each scheme its own `theme-color` matching the background at the very top of the page, so browser chrome blends with the header rather than with a brand color from elsewhere on the page.
- Scheme-dependent colors resolve from the computed scheme, for example through `light-dark()`, with a media-query fallback swapping custom properties where that function is unavailable. A component forced into the opposite scheme re-declares its inherited color properties, because inherited colors arrive already resolved.
- Native controls get explicit colors where an engine would otherwise guess wrong, notably a native `select` background and text color, and `accent-color` carries the brand into checkboxes, radios, and sliders without rebuilding them. Test accent combinations in both schemes; the indicator drawn on an accent background is not guaranteed contrast everywhere.
- State is never carried by color alone: success, error, and selection pair color with an icon, text, or shape. Minimum contrast is 4.5:1 for normal text, 3:1 for large text and for component boundaries and state indicators.
- Forced-colors mode overrides author colors and drops shadows and gradient backgrounds. Boundaries and state that must survive get a border or outline in system colors there, and opting out of forced colors is reserved for places where the color itself is the information, such as a color swatch.

## 8. Locale and Language

- Dates, times, numbers, and currency format through `Intl.DateTimeFormat` and `Intl.NumberFormat` with the user's locale, and plurals through `Intl.PluralRules`. Hardcoded separators and hand-built plural strings are wrong for part of the audience by construction.
- Language comes from the user's stated preferences, `Accept-Language` on the server and `navigator.languages` on the client, never from IP geolocation.
- The document declares its language with `lang`, and content in another language declares its own, because hyphenation, pronunciation, and font choice all depend on it. Brand names, code tokens, and identifiers that must not be machine-translated carry `translate="no"`.
- Copy conventions that belong to one locale, such as heading capitalization style, numeral style, or form of address, are project decisions, not universal rules. Apply the convention the project chose consistently; do not import another locale's convention as a correctness rule.

## 9. Hydration Safety

Where the rendering model hydrates server markup on the client, the first client render must match what the server sent.

- Values that differ by environment, such as current time, locale, time zone, theme, session state, and persisted preferences, resolve on the server, arrive as data, or render as a placeholder at the final size. A header that swaps sign-in for an avatar after load, or a sidebar that flips open, is a layout shift and a trust problem.
- Layout responds to CSS media and container queries, not to a script media query with a server default, so the first paint is already the right shape.
- A controlled input has a change handler and an uncontrolled one a default value; mixing the two shapes is how fields freeze or warn. Suppressing a hydration warning is a documented exception for a value that is genuinely client-only, never a way to silence a mismatch that has a cause.
- Theme resolves before paint through a small blocking step that sets the scheme on the root, so there is no flash of the wrong scheme and no swap after load.

## 10. Hover, Press, and Interactive-State Contrast

- Hover styles sit behind a capability query, `@media (hover: hover) and (pointer: fine)`, so a tap cannot leave a hover state stuck on a touch device. Touch users get press feedback through `:active` and pointer-down instead; the phone-specific catalog lives in [mobile-web.md](mobile-web.md).
- Every interactive element shows hover, press, and focus states, and each state is more prominent than rest without changing geometry: a border that appears only on hover, or text that turns bold and widens, nudges everything beside it. Reserve the border transparently in every state, or change color and shadow instead of size.
- An action revealed on hover is also revealed on keyboard focus and visible by default where hover does not exist. Hover may open a menu; it is never the only way in, and the menu stays open while the pointer moves across it and closes on Escape.
- Dragging disables text selection on the dragged surface only, and every gesture-only action, drag, swipe, pinch, or path, has a tap, click, and keyboard alternative unless the gesture itself is the essential input.

## 11. Interface Text

Limited to labels and errors; there is no copywriting system here.

- A button label names the specific action and its object, so the user can predict the result without reading surrounding text. Generic labels force a guess at the moment of commitment.
- An error message names the problem and the fix or next step, next to the field it belongs to. A message that only reports failure leaves the user to invent the correction.
- A placeholder shows the expected pattern of the value, and a loading label says what is loading. Both are hints that disappear, so neither carries information the user needs after typing starts.
- Counts and quantities render as formatted numbers through `Intl`, including zero and one, with plural forms chosen by rule rather than by string concatenation.

## 12. Build-Time Performance Defaults

Defaults applied while building; field diagnosis and measurement programs are out of scope here.

- Large collections, as a working threshold beyond roughly fifty items, virtualize or defer off-screen rendering with `content-visibility: auto` paired with `contain-intrinsic-size`, so the scrollbar and layout stay honest. Applying it above the fold delays the critical render and is a defect.
- No layout reads during render. Reading geometry after writing to the DOM forces synchronous layout; batch reads together, then writes together, and keep per-keystroke work in controlled inputs cheap enough that typing never waits on rendering.
- Critical fonts preload, one or two files used above the fold, with a fallback whose metrics are matched so the swap does not move text. Preloading everything competes with the content the user came for.
- Asset origins the page will certainly need may be preconnected; speculative connections to origins it might need are wasted work and wasted privacy.
- Motion animates `transform` and `opacity`, lists transitioned properties explicitly instead of transitioning everything, sets the transform origin at the point of contact for surfaces that grow from a trigger, and stays interruptible so input mid-animation is answered, not queued. Reduced motion removes translation, scale, and parallax while keeping changes that explain state. This paragraph is an applied summary; motion decisions belong to `interaction-design`.

## 13. Build-Time Security Defaults

Defaults applied while building; rollout programs for content security policy, trusted types, passkeys, and outbound allowlists are out of scope here.

- User content renders as text by default. Where rich HTML from an untrusted source must render, it passes through the project's existing sanitizing mechanism, and raw injection sinks never receive unsanitized input. Escaping entities produces text, not safe HTML, and does not neutralize a dangerous URL.
- An external subresource loads only with explicit user approval of what and where. When approved, it is pinned to an immutable versioned URL and carries integrity, `crossorigin`, and an explicit referrer policy together; a mutable URL that updates in place cannot carry integrity and needs a different control.
- Outbound links open safely, with `rel` protection for new-tab links and the minimum referrer the destination needs. The document default referrer policy is strict-origin-when-cross-origin or stricter.
- Form markup for sign-in, sign-up, and payment follows the contract in [native-components-and-forms.md](native-components-and-forms.md): correct autocomplete tokens, correct input types, paste never blocked. That contract is interface construction; the authentication and payment systems behind it are not this skill's job, and nothing here authorizes handling anyone's credentials or payment data.

## Anti-Patterns

| Anti-pattern | Why it hurts | Instead |
|---|---|---|
| Clickable `div` or `span` | No focus, keyboard, or role without hand-built replacements | `button` for actions, `a` for navigation |
| Icon button with no name, or a name that disagrees with visible text | Announced as nothing, or as something else | One accessible name matching the visible label |
| Outline removed with no replacement | Keyboard focus becomes invisible | `:focus-visible` style at 3:1 or better |
| Placeholder used as the label | The name disappears as soon as typing starts | Visible associated `label`, placeholder as example |
| Paste blocked in a field | Breaks password managers and one-time codes | Allow paste; validate the value |
| Image without dimensions | Content below jumps when it loads | `width` and `height`, lazy below the fold |
| State kept only in script when it should be linkable | Refresh, sharing, and back button lose the view | Reflect shareable state in the URL |
| Destructive action with no confirmation or undo | One mistap is irreversible | Confirm, or offer an undo window |
| Hover-only action or menu | Unreachable by touch and keyboard | Also reveal on focus; visible without hover |
| Hardcoded date, number, or plural format | Wrong for other locales by construction | `Intl` formatters and plural rules |
| Raw user HTML rendered as markup | Script injection through content | Escape by default; sanitize through the project mechanism |
| `transition: all` | Unintended properties animate and cost layout | List the transitioned properties explicitly |

## Review Pass

For a review task, work this list top to bottom over the files in scope and report through `code-review`, each finding with location, evidence, and fix. The rulebook is the checklist; the report format is not reinvented here.

- Semantics: native element per function, no clickable generic element, heading outline without skips, landmarks present, skip link where navigation repeats, media alternatives present.
- Names: every control labeled with a clickable label, every icon button named, decorative graphics silent, images with purpose-appropriate alternative text, async updates announced once through a polite live region.
- Focus and keyboard: visible `:focus-visible` everywhere, no outline removed without replacement, sticky chrome never covering focus, full keyboard path in visual order, autofocus justified or absent, targets at least 24 by 24 and 44 by 44 on coarse pointers.
- Forms: correct types, `inputmode`, names, and autocomplete tokens; paste allowed; spellcheck off where it corrupts codes and usernames; submit enabled until the request starts with a pending indicator; errors inline, naming the fix, with focus moved to the first error; unsaved changes warn before navigation.
- Media: dimensions on every image, video, and embed; lazy below the fold; priority only on the critical image; decorative motion stops under reduced motion and long autoplay can pause.
- Content: long, empty, and missing values render intentionally; truncating children can shrink; changing numbers use tabular figures; no broken shell for empty data.
- Navigation: shareable state in the URL, real links for navigation, destructive actions confirmed or undoable.
- Theming mechanics: `color-scheme` on the root, `theme-color` per scheme, native control colors explicit, state never by color alone, contrast at 4.5:1 and 3:1 where each applies, forced-colors boundaries intact.
- Locale: `Intl` formatting and plurals, language from user preference, `lang` declared, untranslatable tokens marked.
- Hydration: first client render matches the server, environment-dependent values resolved or placeholder-sized, layout by CSS rather than script defaults.
- Interaction states: hover gated by capability, press feedback on pointer-down, states more prominent without geometry change, hover-revealed actions reachable without hover, gesture-only actions with tap and keyboard alternatives.
- Performance defaults: large lists virtualized or deferred with intrinsic size reserved, no layout reads in render, batched DOM reads and writes, cheap controlled inputs, critical fonts preloaded with matched fallback metrics.
- Security defaults: user content escaped or sanitized through the project mechanism and never raw, external subresources approved, pinned, and integrity-checked, outbound links safe with minimal referrer.
- Motion summary: transform and opacity only, explicit transition properties, interruptible, reduced motion honored.
