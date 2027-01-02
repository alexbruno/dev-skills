# Responsive CSS

Rulebook for laying out web interfaces that adapt to the space a component actually gets, at any container width, text size, and writing direction. Read it at the layout step, after setup detection has established the project's CSS approach and browser support policy. Every feature below carries its fallback: Baseline Widely available features need none, anything short of that ships with the documented fallback or an explicit support-policy decision recorded for the project, verified against current support at use time. Token material stays at CSS mechanics depth; token architecture and governance belong to `interface-design`. Library and polyfill mentions are recommendations requiring explicit user approval, never automatic steps.

## 1. Layout Decision Rules

Decide per container, from the top, and stop at the first match. Layouts nest, so a page grid contains flex rows contains intrinsic-sized chips.

1. A single row or column is flexbox, one dimension, content-first.
2. A descendant that must align to an ancestor's tracks is subgrid, relationship-first.
3. A structure with rows and columns together is grid, layout-first.
4. Long prose in balanced columns is multi-column.
5. Varied heights packed tightly is grid with dense flow today, only where visual order diverging from document order is acceptable, which excludes interactive content.

- Reach for intrinsic sizing and flexible tracks before fixed sizes: `min-content`, `max-content`, `fit-content()`, `fr`, and `minmax()` let content and available space negotiate, so the same component survives a sidebar and a full page. A fixed width is a decision that the content will never be longer, in any language, at any text size.
- Space siblings with `gap` and pad containers with `padding`, instead of margins sprinkled on children that collapse, double, or leak at the edges.
- Use logical properties, `inline-size`, `block-size`, `margin-inline`, `padding-block`, `inset-inline-start`, when the layout should mirror in right-to-left or vertical writing. Ask whether the value should flip; when it should not, a physical property says so honestly.
- Push one item to the end of the main axis with an auto margin on that item, and center with `place-content` or `place-items` rather than absolute positioning arithmetic.
- Prefix positional alignment with `safe`, as in `align-items: safe center`, so content larger than its container aligns to the start instead of clipping its beginning out of reach, focusable content included.
- Never reorder interactive content visually only, through `order`, reversed flex direction, or dense grid flow. Focus and reading order follow the document; a visual order that disagrees strands keyboard users. Reorder the document, or accept the document order.
- Do not size a container and its children to fill each other. One side gets a definite size, from content, from the layout, or from a constraint, and the other side responds.
- Cascade stays predictable through layers declared in order up front and `:where()` for defaults that should lose to any deliberate rule. Specificity arms races and global resets that no component can override are how a stylesheet stops being maintainable; scope resets to the element types they mean.

## 2. Flex and Grid Mechanics

- Flex rows that can overflow wrap. A non-wrapping row without its own overflow handling leaks past narrow viewports, and controls in a toolbar or nav that cannot shrink below their labels must wrap rather than clip.
- Items that hold long unbreakable content, such as a URL, an identifier, or a truncating label, get `min-inline-size: 0`. Flex and grid items refuse to shrink below their content by default, which is the single most common cause of a row pushing its trailing action off-screen. Fixed-size siblings, avatars, icons, badges, and actions, get `flex-shrink: 0` so the flexible middle is what yields.
- Size flex items with the shorthand, `flex: 1 1 250px`, and do not also set `width` on the same item; the basis wins and the width is silently ignored. `justify-self` does nothing on a flex item; auto margins do that job.
- Unknown column count is `repeat(auto-fit, minmax(min(100%, 16rem), 1fr))`: columns appear and disappear with available width, the `min(100%, ...)` guard keeps a column from exceeding a container narrower than the minimum, and the layout reflows when text grows. Choose `auto-fit` when the last row should stretch and `auto-fill` when empty tracks should keep their minimum as ghost slots.
- Known structure with named regions is `grid-template-areas`, where the template reads as the page it produces. Explicit tracks come before any subgrid declaration in the same cascade, so an engine without subgrid still gets a working layout from the fallback tracks.
- Subgrid aligns grandchildren across siblings, card headers, bodies, and footers lining up across a row even when one card omits a region. Use it on the axis that needs alignment; subgrid on both axes with a variable child count drops extras into the last track.
- An auto-fit or auto-fill grid needs a definite inline size to divide. Inside an unsized flex item or an inline grid, the column count is unpredictable; give the container a size or choose a different layout.

## 3. Container and Style Queries

A component responds to its container; the page and user preferences respond to media queries. That split is what makes a component reusable in a sidebar, a dialog, and a full page without knowing where it lives.

- Declare the container before querying it: `container-type: inline-size` on a wrapper for width-driven layout, named with `container-name` when nested contexts could collide, so a query targets the intended ancestor. A container query styles descendants, never the container itself, so the element that changes and the element that measures are different elements.
- `container-type: size` measures both axes and applies size containment, so the container needs a definite block size or its descendants collapse. Width-only layout wants `inline-size`; reaching for `size` without a height is a collapse waiting for content.
- Container units, `cqi` and `cqb` logical, `cqw` and `cqh` physical, size type and spacing as a proportion of the component. Outside a qualifying ancestor they fall back to small-viewport units, so a component using them declares its container rather than assuming one.
- Fallback contract: the default layout is the safe stacked one, a media query may progressively widen it, and where container queries are supported they take over and reset the media-query fallback if the two would fight. An older engine keeps a usable layout that is merely less precise about which container it sits in.
- Style queries read a custom property on an ancestor, so a density or theme token set once on a section restyles descendants without markup or script per component. The queried container needs no `container-type`, and the container itself cannot be styled by its own query.
- Fallback contract for style queries: where the variant is decorative, such as a density preference, no fallback is owed. Where it is central, an attribute on the markup with `:where()` selectors carries the same variants, accepting that nested overrides resolve by source order rather than by nearest ancestor. Feature-detect before relying on either path for behavior.

## 4. Fluid Scaling

- Fluid type and spacing combine a font-relative term with a viewport or container term inside `clamp()`, for example `clamp(2rem, 1rem + 5vw, 4rem)` for a heading or `clamp(1rem, 5cqi, 2.5rem)` inside a component. The font-relative term is what lets browser zoom and root font size keep working; a viewport-only size ignores both.
- The maximum is at most 2.5 times the minimum. Past that ratio, zooming stops enlarging text before it reaches 200 percent, and the fluid scale becomes the reason text cannot be read larger.
- Prefer container units over viewport units for component-internal proportions, so the same card scales in a narrow column and a wide one. Fallback contract: declare the viewport-based `clamp()` first and upgrade to container units behind `@supports (font-size: 1cqi)`, then test the fallback, because scaling by screen instead of by component is a different design.
- Text containers grow with their content: `min-block-size` where a minimum is needed, never a fixed height or a restrictive maximum that clips when line height, letter spacing, or word spacing increase. Line height is unitless, font size is in `rem` or `em`, and the root font size is left to the user and the browser rather than pinned in pixels.
- Breakpoints that respond to space for text use `em`-based thresholds or container queries, so raised text size moves the breakpoint instead of squeezing larger text into a layout chosen for smaller text. Reflow holds at 320 CSS pixels wide without two-dimensional scrolling, except where two dimensions are essential to the content, such as a data table in its own scroller.

## 5. Parent Styling With `:has()`

- Style a parent by the state or presence of a child instead of toggling classes from script: a label wrapping a checked control, a field group containing an invalid field, a card that gains a side column only when it has media, a row elevated while its link is focused. The base layout lives on the container, and the `:has()` rule redefines custom properties or layout for the active case; `:not(:has(...))` addresses the absent case explicitly.
- Scope the selector to the component. Anchoring a local change on `body` or another broad ancestor makes every matching descendant a recalculation candidate and couples the component to the page.
- Parent emphasis never replaces the child's own message: a field group tinted because a field is invalid still needs that field's visible error text naming the fix.
- Fallback contract: decorative parent styling is progressive enhancement and owes no fallback. Layout-critical parent styling gets a class-based fallback behind `@supports not selector(:has(*))`, with the class applied where presence or state is known at render time when possible, and by a small feature-detected script only when it is not.

## 6. Overflow and Truncation

- Decide overflow deliberately. `overflow: auto` scrolls only when content exceeds the box; `overflow: clip` clips without creating a scroll container, so nothing inside can be scrolled into view by script or keyboard; `overflow: hidden` clips and creates a scroll container, which can trap focusable content out of sight. Clipping to hide a layout problem is never the fix; make the wide element fit.
- Never suppress horizontal page scrolling by clipping `html` or `body`. Content past the edge becomes unreachable instead of fixed. Find the element that is too wide, usually an unshrunk flex child, a fixed width, or `100vw` counting the scrollbar, and size it correctly; full width is `100%`.
- Single-line truncation keeps the full text in the document: `white-space: nowrap` with `overflow: hidden` and `text-overflow: ellipsis` clips only the painting, so assistive technology, find-in-page, and copy still get the whole value. Never cut the string in script to fit. Truncation always pairs with a route to the full value, a detail view, an expanded state, or the same value in full nearby; a tooltip alone is unreachable by touch and keyboard.
- Where items differ at the end, file names, paths, identifiers, keep the ending visible by truncating the middle part and letting the suffix sit unshrunk after it, instead of end-truncating every item into the same prefix.
- Multi-line clamp uses the specified trio, `display: -webkit-box` with `-webkit-box-orient: vertical` and `-webkit-line-clamp`, plus the unprefixed `line-clamp` declaration for engines that adopt it, and `overflow: clip`. Clamping is for previews whose full text lives elsewhere; numbers, amounts, and dates the user compares are never clamped or truncated, they get room.
- String breaking matches the string: `overflow-wrap: break-word` for ordinary text, `anywhere` reserved for elements holding unbreakable strings such as links, code, and identifiers, because `anywhere` also lets flex items and table cells shrink below their longest word and break common words mid-word. `word-break: break-all` is not a substitute; it breaks where it need not.
- Replaced elements, images, video, canvas, frames, are inline by default and can leave a baseline gap under themselves. Make them block-level in layout contexts instead of clipping the gap away, and reserve their space with dimensions or `aspect-ratio` so arrival does not shift layout.

## 7. Responsive Tables

- Start from a semantic table with caption, header cells, and row headers; responsiveness is layered on structure, never traded for it. A table rebuilt from generic elements loses the cell-to-header relationship every adaptation below depends on.
- The wrapper scrolls, not the page: `overflow: auto` with a maximum inline size, focusable with `tabindex="0"`, named as a region by its caption or label, so keyboard users can scroll it and assistive technology can announce what it is.
- Column and row headers stick while the body scrolls, with an opaque background and explicit stacking, using logical insets so the sticky row header follows the inline start in right-to-left layouts. Separate border model with zero spacing keeps sticky borders honest.
- In a narrow container, queried by container rather than viewport because a table in a sidebar is narrow on a wide screen, the table may stack into per-row blocks with each cell labeled by its column. Every column gets its label, the header row leaves both the visual layout and the accessibility tree in that mode, and the row header stays identifiable. Stacking is a presentation of the same data, so no value exists only in the wide layout.
- Long cell text truncates on one line by the rules above or wraps by decision; it never shrinks the table into illegibility. Numeric columns use tabular figures, and a table whose columns must not reflow as rows arrive uses fixed layout with explicit column widths.

## 8. Sticky Headers and Scroll Affordances

- Sticky chrome reserves its height in `scroll-padding` on the scroller, so focused elements and anchor targets land below it, and a header that changes height when it sticks keeps its in-flow height constant, scaling contents by transform instead of shifting everything beneath it.
- A stuck-state appearance, shadow, background, compaction, is an enhancement layered on a header that already reads correctly unstuck. Fallback contract: without scroll-state support the header simply sticks unchanged, which is acceptable for most surfaces; only when the transformation is critical does a feature-detected observer toggle a class carrying the same styles. Changing the stuck header's box size needs care, because content below compensating can push it out of the stuck state and oscillate.
- A scrollable region hints that more content exists in a direction, with a shadow where text must stay legible to the edge and a fade where items are cut mid-item, and the hint disappears at the end it points to. The hint supplements a visible scrollbar; it never replaces it, and removing the scrollbar to rely on a hint makes the region undiscoverable.
- Fallback contract: hints are enhancement and may be omitted where a scrollbar is visible. Where the scrollbar is hidden by design, a fallback hint is owed, through scroll-driven animation, a background-attachment shadow on a solid background, or observed sentinel elements toggling edge classes, in that order of preference.
- Nested scrollers contain their overscroll so reaching the end of a sheet, sidebar, or list does not chain into scrolling the page behind it. The page itself keeps its default overscroll unless pull-to-refresh or rubber-banding is the specific problem being solved; phone behavior details live in [mobile-web.md](mobile-web.md).

## 9. Token Mechanics

Mechanics only: how custom properties behave as CSS, not which tokens a design system should have. That architecture belongs to `interface-design`.

- Name non-trivial values once as custom properties instead of scattering literals, so a value that must agree across components has one place to change. Trivial values, zero, transparent, inherit, stay literal. Tiers stay proportional to scope: literal values, semantic aliases, and component-level properties only where a component genuinely re-themes; a small surface needs fewer tiers, and existing project conventions win over inventing a new scheme.
- Custom properties inherit and resolve where they are used, which is what lets a section-level token restyle descendants and lets style queries read it. A property registered as a color type resolves early and passes down only the resolved color, so scheme-dependent tokens stay unregistered unless a frozen snapshot is the intent, and a subtree that overrides the scheme re-declares inherited color properties even to the same token.
- Prefer native conventions over duplicated knowledge: `currentColor` for icon and border color that follows text, `inherit` and `unset` where they state intent, `em` where size should track local text, container units where it should track the component. Duplicated code is not duplicated knowledge; the goal is one place where a decision lives.
- A token used for spacing or type that is coupled to text scales in relative units, so raised text size grows its container instead of clipping inside it. Spacing independent of text may stay fixed only where it cannot cause clipping, overlap, or loss at larger text sizes.

## 10. Animating to Intrinsic Sizes

- Animating between a fixed size and an intrinsic keyword such as `auto` or `max-content` is possible where the engine supports size interpolation, opted into on an ancestor, with the transition on the sized property. One end of the animation is a fixed length or percentage; animating between two intrinsic keywords is not supported, and calculations over an intrinsic size declare the plain keyword first so an engine without support keeps a valid declaration.
- This is allowed only where layout stability permits it. Expanding a region the user just opened is expected movement; resizing a region because data arrived, a label changed, or a hover started is a shift, and reserving the final size is the fix instead. The stability rules live in [layout-stability.md](layout-stability.md).
- Reduced motion disables size transitions, the collapsed end state leaves the accessibility tree when the animation completes, and the trigger's expanded state stays synchronized throughout. Fallback contract: without support the size jumps instantly to its target, fully functional without polish, so no script height measurement or maximum-height hack is owed.

## Anti-Patterns

| Anti-pattern | Why it hurts | Instead |
|---|---|---|
| Fixed widths chosen against demo content | Longer text, translation, or larger fonts overflow | Intrinsic sizing, `minmax()`, wrap or truncate by decision |
| Flex child with no `min-inline-size: 0` | Row pushes its trailing action off-screen | Let the flexible middle shrink; fixed siblings do not |
| `order` or dense flow on interactive content | Visual order and focus order disagree | Reorder the document itself |
| Media queries for component layout | Component breaks in a narrow container on a wide screen | Container queries, media queries for page and preferences |
| Viewport-only fluid type | Zoom and root font size stop enlarging text | `clamp()` with a font-relative term, maximum at most 2.5 times the minimum |
| `:has()` anchored on `body` for a local change | Broad recalculation and page coupling | Scope the selector to the component |
| Clipping `html` or `body` to stop sideways scroll | Overflow content becomes unreachable | Size the too-wide element correctly |
| Truncating the string in script | Assistive technology, find, and copy lose the full value | Clip the painting; keep the full text in the document |
| `overflow: hidden` to mask a layout bug | Creates a scroll container that can trap focus | Fix the sizing; choose clip, auto, or visible deliberately |
| Table rebuilt from generic elements | Cell-to-header relationship is lost | Semantic table with a scrolling, named wrapper |
| Scrollbar removed, hint only | Region becomes undiscoverable | Visible scrollbar plus an edge hint |
| Height animation on data arrival | Neighbors move without the user asking | Reserve final size; animate only user-initiated expansion |
