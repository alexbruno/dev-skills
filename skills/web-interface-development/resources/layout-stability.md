# Layout Stability

Catalog for content that moves when the user did not move it: text reflowing as a font swaps in, a button pushed down by a late banner, a count jittering its neighbors, the whole page stepping sideways when a scrollbar appears. Read it wherever a surface loads data, fonts, or media, and when diagnosing a jump. The governing rule is that the final size is known before the content arrives, through reserved space, explicit dimensions, matched font metrics, or a placeholder the same size as what replaces it. Movement that answers the user's own action at the moment they act, opening an accordion, expanding a row, adding an item, is the interface responding and is not a shift. Movement explained by arriving data, a swapping font, an appearing banner, or a result landing a second after the click is. The element that moved is rarely the cause; look at what above or beside it changed size.

## Symptom Index

| Symptom | Cause | Fix |
|---|---|---|
| Whole page shifts a few pixels early in the load | Web font swaps over a fallback with different metrics | Metric-matched fallback face, critical fonts preloaded |
| Content below an image, video, or embed jumps down | Media rendered without dimensions | `width` and `height`, or `aspect-ratio`, before bytes arrive |
| A section appears between existing ones and pushes them down | Conditional block rendered only once data says it exists | Reserve its space, place it where it pushes nothing, or render it on the server |
| List collapses to a spinner on refetch, then returns taller | Previous data cleared while the next load runs | Keep previous data on screen with a quiet pending indicator |
| Rows grow slightly when real content replaces the skeleton | Skeleton sized to font size, count, or padding the content does not share | Skeleton at the content's real size, ideally the component's own loading state |
| Numbers jitter and neighbors move as values update | Proportional digits and strings that lengthen | Tabular figures and reserved width |
| Button resizes as its label changes | Width derived from the current label | Size to the longest label; spinner over hidden text |
| Card or tab nudges on hover, focus, or selection | A border or bold weight that exists in only one state | Reserve the border and the bold width in every state |
| Submit button moves when an error appears | Error text inserted into the flow above it | Reserve the error line, or place errors where they push nothing |
| Page steps sideways when content grows or a dialog opens | Scrollbar appearing, or scroll lock removing it | `scrollbar-gutter: stable` |
| Full-height sections resize while scrolling on a phone | Dynamic viewport units tracking collapsing chrome | Small viewport units for layout heights |
| Header, sidebar, or theme swaps after load | Server and client resolving different layouts | Resolve on the server, or placeholder at final size |
| Reading position jumps when items load above | Insertion above the reader without anchoring | Do not insert above the reader; preserve position when prepending |
| Third-party slot collapses, expands, or changes size | Slot size unknown until filled | Reserve the typical size; never collapse an empty slot after load |

## 1. Reserve the Final Size

Every fix in this catalog is one of four moves, chosen before the content exists: reserve the space the content will occupy, place the content where its arrival pushes nothing, such as the end of the page or a fixed overlay, render it on the server so it is present at first paint, or size a placeholder to match it exactly. Hiding the page until everything loads, fading content in so the jump feels smoother, delaying the render, and pinning a minimum height on a wrapper are not fixes; the shift survives and the page got slower to hide it. A fade over moving content is a slower jump.

Fix causes at their source, in the shared component rather than on each page that uses it. A dozen shifted rows across several pages are usually one avatar, card, or banner without dimensions, and one correction.

## 2. Fonts

- The common case is a web font swapping in over a fallback whose metrics differ, so every line reflows and breaks in new places at once. Declare a fallback face whose metrics are adjusted to match the web font, with `size-adjust` and ascent, descent, and line-gap overrides, and put it in the stack directly behind the web font.

```css
@font-face {
  font-family: "Brand Sans Fallback";
  src: local("Arial");
  size-adjust: 104%;
  ascent-override: 92%;
  descent-override: 24%;
  line-gap-override: 0%;
}

body {
  font-family: "Brand Sans", "Brand Sans Fallback", system-ui, sans-serif;
}
```

- The override values are generated from the actual font files, by the project's existing font tooling or a metric-matching utility the user approves adopting. Guessed values move the shift instead of removing it. The numbers above illustrate the shape, not a recipe to copy.
- Preload only the one or two font files used above the fold, with the font preload form including `crossorigin`, and preload the weights actually used there. Headings shifting while body text holds still usually means the display face was not preloaded, and bold or italic jumping separately means only the regular weight was, leaving the others synthesized and then swapped. A variable font file covering the used weights removes that class entirely. Preloading every weight and family competes with the content the user came for.
- Choose the display strategy deliberately. A swap strategy with a matched fallback changes letterforms without moving layout. A blocking strategy shows invisible text, then lays out with the real font and pushes content when it appears. An optional strategy avoids the swap entirely at the cost of a first visit possibly keeping the fallback for the whole page; that trade is right only where any swap is unacceptable.
- Icons are inline SVG with explicit `width` and `height`, not an icon font. A font-delivered icon renders as a letter, a square, or nothing until the font arrives, then pops into a different size.

## 3. Media, Avatars, and Embeds

- Every `img` carries `width` and `height` attributes with its intrinsic size, with fluid CSS keeping the ratio, so the browser derives the aspect ratio before a byte arrives. The same reservation covers video, frames, and embeds, which otherwise start at a default replaced-element size and pop to their real one: declare the dimensions, or `aspect-ratio` with full width on the element or its wrapper.
- User-uploaded and managed-content images get their dimensions stored at upload time and rendered from that record. Rich text and markdown rendering adds dimensions when the content is rendered, not as an afterthought in the browser.
- An avatar sizes its wrapper, not the loaded image. The fallback, initials or an icon, occupies the same box as the photo, so a missing, slow, or broken image changes the contents of the slot and never its size. Media positioned to fill a parent collapses when the parent has no size; the parent gets an explicit size or `aspect-ratio`.
- An embed whose script injects content of unknown height loads inside a wrapper with a minimum height matching its typical rendered height, so its growth steps happen inside reserved space.
- Inline SVG carries `width` and `height` attributes. Without them it can render at a default size, or full width, until CSS arrives and shrinks it.
- A carousel whose slides differ in height fixes the track to the tallest slide or to an aspect ratio, instead of resizing the page on every advance. Media loading priority and lazy loading rules live in [interface-rules.md](interface-rules.md); dimensions are owed regardless of when the bytes arrive.

## 4. Async Blocks, Skeletons, and Refetch

- A conditional block, pending invites, a usage warning, an upsell, is placed before anyone knows whether it exists: its space reserved, its position at the end of the page or in an overlay, or its rendering done on the server. Inserting it between existing sections after load pushes everything below it under the user's pointer.
- A loading fallback is the content's size, not a spinner in a collapsed region. The same holds for a lazily loaded component, whose placeholder matches its final box, and nothing above the fold is lazy-loaded into a hole. A fallback that renders nothing is a pop-in by design.
- Refetch keeps the previous data on screen. Filtering, sorting, and paginating update in place with a quiet pending indicator instead of clearing to a spinner and rebuilding taller; whatever data layer the project already uses, its keep-previous-data option is the mechanism, and the indicator itself occupies reserved space rather than pushing the list.
- A skeleton is sized to the real content or it is a shift with extra steps. Its text bars sit inside boxes of the line's full line height, not the font size, because a bar matched to a 14px font in 20px lines leaves every row 6px short. Its row count comes from the page size or the last known count, not a fixed three. It includes every line the typical item has, including optional ones like a description or tags. Rendering the real component in a loading state, same padding, gaps, and structure, keeps the skeleton from drifting away from the content as the component evolves.
- Tables that must not reflow as rows arrive or sorting changes use fixed table layout with explicit column widths and tabular figures in numeric columns, instead of auto layout recomputing widths from whichever rows are present. A count that appears in a header once loaded reserves its width from the start, or sits where its growth pushes nothing.

## 5. Text, Numbers, and Changing Labels

- Values that change or align in columns use `font-variant-numeric: tabular-nums`, so a ticking timer, an updating price, and a counter crossing from 9 to 10 hold their width. Declare it after any `font` shorthand, which resets it. Where the string itself lengthens, a duration gaining a unit or a count gaining a digit, reserve a minimum width in `ch` for the realistic maximum, or place the value where growth pushes nothing, such as right-aligned at the end of a row. Formatting the value itself is covered in [worst-case-data.md](worst-case-data.md).
- A button whose label changes, save to saving to saved, copy to copied, follow to following, is always as wide as its longest label. Overlay all of its labels in one grid cell, inactive labels held at `visibility: hidden` so their space still counts toward the size. A spinner replacing the label keeps the text in place, hidden the same way, with the spinner laid over it. The changing status stays announced to assistive technology through the page's live region; reserving geometry never silences the update.
- Text that turns bold on hover or selection is wider bold, and shifts its neighbors. Reserve the bold width with a hidden bold copy of the same text, kept out of the accessibility tree and out of find-in-page, or change color and shadow instead of weight. The same applies to an animated variable-font weight, which changes width as it moves; animate a property that does not, or reserve the widest state.

## 6. Interaction-State Shifts

- A border that appears only on hover, focus, or selection nudges the element and everything beside it by its width. Carry a transparent border in every state and color it in the active one, or express the state with shadow or outline, which do not affect layout. Interactive states grow more prominent without changing geometry, per [interface-rules.md](interface-rules.md).
- An error message reserves its line under the field from the start, or errors are summarized where they push nothing the user is about to tap. An inline status appearing beside a button, saved, copied, reserves its space or becomes a tooltip or toast. Toasts and banners that arrive after load are fixed-position overlays, never inserted into the document flow above content in use.
- Expansion the user just requested is expected movement. Expansion that happens on its own, an auto-opening preview, or a result inserted a second after the click, is a shift: show the pending state at the final size immediately when the action starts, then fill it when the result lands.

## 7. Overlays, Banners, and the Scrollbar

- When a page grows long enough to scroll, the appearing scrollbar narrows the layout and everything steps sideways. `scrollbar-gutter: stable` on the root reserves the gutter whether or not the scrollbar is present. The mirror case is a dialog or menu whose scroll lock removes the scrollbar and shifts the page the other way; the same reservation answers it, and where the gutter property is unavailable under the support policy, compensating padding equal to the scrollbar width is the fallback, applied to fixed headers as well as the page.
- Test this class with scrollbars always visible. Overlay scrollbars, the default on some systems, hide the entire category from the developer while users with classic scrollbars see every jump.
- A consent banner, announcement bar, or new-version notice is rendered on the server so it exists at first paint, or presented as a fixed overlay, typically at the bottom. Sliding it into the flow at the top after load pushes the page under a pointer already moving toward a target.

## 8. Viewport Units

Layout heights on a phone use small viewport units, `svh`, which hold still as browser chrome collapses and expands. Dynamic units, `dvh`, track the chrome, so a full-height section sized with them resizes mid-scroll and recomputes everything inside it; reserve them for app shells and full-screen overlays that should follow the chrome. The large unit and plain `vh` describe the chrome-collapsed height, so a hero sized with them hides its bottom behind the bar on load. Full width is `100%`, never `100vw`, which counts the scrollbar and shifts content sideways. The phone-side reasoning lives in [mobile-web.md](mobile-web.md).

## 9. Server-Rendered Versus Client-Resolved Layout

Where the rendering model hydrates, the server sends one layout and the client must not visibly swap in another. The full hydration contract is in [interface-rules.md](interface-rules.md); the stability cases are these.

- Session-dependent chrome, a sign-in action becoming an avatar and menu, resolves on the server. Where it cannot, the placeholder occupies the signed-in layout's size, so the swap changes contents, not geometry.
- Persisted layout state, a collapsed sidebar, a density choice, is stored where the server can read it and rendered in its final state, instead of rendering open and collapsing after load. Theme resolves before paint so neither colors nor theme-dependent layout swap.
- Layout responds to CSS media and container queries, never to a script query with a server default that paints the mobile layout and then the desktop one. A component that renders nothing until mounted renders its server-safe form at the same size instead.
- Dates, times, and numbers format with the user's locale and time zone on the server, or render in a fixed-width placeholder, so hydration does not change their length. Critical CSS for the route is present before first paint; a late stylesheet chunk reflows unstyled content into place.

## 10. Scroll Anchoring and Insertion

- Nothing loads in above a reader. Items, images, and slots inserted above the viewport move the text being read, and scroll anchoring, where the engine supports and enables it, only compensates; support varies, so verify rather than assume. The reliable pattern is to hold new content behind an explicit affordance, a pill announcing new items, and insert on the user's action.
- Prepending, such as loading older messages at the top of a conversation, preserves position deliberately: measure the scroll height before insertion and add the difference to the scroll offset after, so the same message stays under the reader's eyes.
- Anchor targets carry `scroll-margin` for sticky chrome, and space above the target is reserved by the rules in this catalog, so a jump lands where it aimed even after late content arrives. Back navigation restores scroll position after the list data is ready, or the list is cached so it renders immediately at its restored size; restoring against an empty list lands in the wrong place and then jumps again.

## 11. Third-Party Slots

Content the project does not control still owes the page a stable box. A slot whose filled size is unknown reserves a minimum height for the most common size served in it, and an empty slot never collapses after load, because collapsing moves everything below it just as surely as expanding does. Widgets that arrive late, chat launchers, consent managers, feedback tabs, are fixed-position overlays rather than flow content. An embedded frame gets its size reserved from outside, by dimensions or aspect ratio on the frame or wrapper, since nothing inside it can be sized from the host page. Whether an external subresource may load at all, and under what approval, is governed by [interface-rules.md](interface-rules.md); this section governs the box it lands in.

## 12. Measurement and Its Caveats

Measure, then look. The Layout Instability API records elements that changed start position from one frame to the next, and several real movements escape it entirely: movement done with `transform`, which does not affect layout; shifts inside cross-origin frames, which are not reported to the host page; an element growing without moving anything else, such as a box extending at the bottom of the page; and shifts entirely outside the viewport. Width changes in place are the frequent blind spot: with no neighbor displaced, nothing is recorded, while the user plainly sees the text jitter. A clean measurement is evidence, not proof.

- Verify under the conditions users actually load in: network throttled, cache cold, at a phone width and a desktop width. A layout that holds still only on a fast connection with a warm cache and locally installed fonts has not been verified; the developer's machine is the one environment where these defects hide.
- Watch the page assemble, in a recording or live under throttling, before and after the fix under the same conditions. The measurement finds most shifts; watching finds the rest, including everything the API misses.
- Check the interaction cases, not only load: submit a form with errors, activate every button whose label changes, let counters and timers update, hover links and tabs, open dialogs and menus, scroll an endless list to its end and wait, and leave the page open past a toast or banner. The shifts that make people tap the wrong thing happen after load.
- Rank findings by harm: an interactive element moving while tappable, so the user can hit the wrong target, outranks visible content jumping unexplained, which outranks small repeated jitter. Report through `code-review` with location, evidence, and fix.
- Measurement tooling is whatever the project already has: its existing test setup, browser performance tooling, and shift-region highlighting. Installing a measurement harness, a browser, or a media tool is a recommendation requiring explicit user approval naming what and where, and no harness code ships in this skill. Where no tooling is available, reason from this catalog and state which findings were measured and which inferred.

## Anti-Patterns

| Anti-pattern | Why it hurts | Instead |
|---|---|---|
| Hiding the page until everything loads | The shift survives; the page is slower to hide it | Reserve final sizes so first paint is the final layout |
| Fading or delaying content to soften a jump | A slower jump is still a jump | Fix the size that changed |
| Minimum height pinned on a wrapper | Masks one shift, breaks under real content | Reserve each arriving block's own size |
| Guessed font metric overrides | Moves the shift instead of removing it | Generate overrides from the actual font files |
| Preloading every font weight and family | Competes with above-the-fold content | One or two critical files, weights in use |
| Icon font for interface icons | Letters and squares until the font lands, then a pop | Inline SVG with dimensions |
| Skeleton with fixed row count and font-size bars | Grows or shrinks when content replaces it | Page-size count, line-height bars, real component loading state |
| Clearing data to a spinner on refetch | List collapses and rebuilds taller | Keep previous data with a quiet pending indicator |
| Proportional digits in updating values | Width jitter on every update | Tabular figures and reserved width |
| Border or bold weight in one state only | Neighbors nudge on hover and selection | Transparent border and reserved bold width in every state |
| Toast or banner inserted into the flow | Pushes content under the user's pointer | Fixed overlay, or server-rendered at first paint |
| `100dvh` sizing scrolling sections | Resizes mid-scroll as chrome collapses | `svh` for layout heights, `dvh` for shells and overlays |
| Inserting new items above the reader | Reading position jumps without the user's action | Hold behind an affordance; insert on request |
| Collapsing an empty third-party slot | Everything below moves up after load | Reserve the typical size and keep it |
| Judging stability on a fast, warm-cache load | The defects only appear under real conditions | Throttled, cold cache, two widths, watched |
| Trusting the measurement alone | Transforms, frames, growth, and off-screen shifts are invisible to it | Measure, then watch the page assemble |
