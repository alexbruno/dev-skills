# List Performance

Rulebook for building and fixing scrollable collections in React Native. Read it before writing or optimizing any list, feed, grid, or long scrollable surface. Library names below are recommendations to evaluate against what the project already uses; adding a dependency requires explicit user approval.

## 1. Virtualize by Default

Render scrollable collections through a virtualizing list component, including short ones such as settings, profiles, and search results. A plain scroll view mounts every child up front, so a 50-row screen pays for 50 mounted rows even when about 10 are visible; a virtualizer mounts roughly the visible window and recycles or windows the rest, which cuts mount time and memory on every screen that scrolls.

- If the project already has a virtualizer, use it consistently. If it has none beyond the built-in list components, evaluate a dedicated virtualizer as a recommendation: options in this space include LegendList and FlashList, which share the familiar `data`, `renderItem`, and `keyExtractor` shape. Judge by recycling behavior, heterogeneous item support, maintenance, and fit with the project's React Native version, not by habit.
- Give the list a stable `keyExtractor` based on item identity, never the array index for data that can reorder, insert, or delete.
- Provide a realistic estimated item size when the virtualizer asks for one, per item type when sizes differ by type. A wrong estimate shows up as blank areas and scroll jumps.
- Keep the data reference stable. Mapping or filtering the array on every render, for example on each keystroke, creates new item references and defeats recycling; pass stable data and transform inside items, or memoize the derived array so inner object references survive. A new array whose items keep their identity is acceptable; new item objects are not.

## 2. Keep Items Lightweight

A virtualized list renders many items during a fast scroll, so item cost is multiplied. Treat each item as a small rendering function that receives prepared props and returns elements.

- No data fetching, subscriptions, or queries inside items. Fetch once at the parent or screen level and pass pre-computed values down.
- No expensive computation in items. Format, sort, group, and aggregate at the parent, memoized there, and pass results as props.
- Minimize hooks and context reads in items. A broad context value re-renders every item that reads it whenever any part changes. Prefer narrow selectors: when the project uses a selector-based store such as Zustand, an item subscribing to a single boolean, for example membership in a `Set` built once at the root, re-renders only when that boolean flips. Prefer `Set.has` over `Array.includes` for membership checks inside items.
- Hoist expensive object creation out of items and render paths. Creating `Intl.DateTimeFormat`, `Intl.NumberFormat`, or `Intl.RelativeTimeFormat` instances is costly because each one parses locale data; create formatters once at module scope when locale and options are static, and memoize them when they vary.

## 3. Memoization That Actually Holds

Memoization only helps when props compare equal. Design item props so shallow comparison succeeds.

- Pass primitives where possible: strings, numbers, and booleans compare by value, while a fresh object prop compares by reference and re-renders even when its contents are identical. Pass the fields the item needs, not the whole record, when the record identity is unstable.
- Create no inline objects in `renderItem`: no object literals assembled per row, and no inline style objects whose identity changes each render. Derive visual variants inside the item from primitive props, and hoist static styles to module scope or a stylesheet, selecting between pre-made style objects.
- Hoist callbacks to the list root. Create one stable handler that receives the item identifier, and let each item call it with its own id. A fresh closure per item per render breaks memoization for every row. When the item must bind its id, bind it inside the memoized item keyed on that id, not in `renderItem`.
- Keep `renderItem` and `keyExtractor` references stable when the React Compiler is not enabled; with the compiler enabled, manual memoization matters less, but stable data and item references still decide recycling quality. See [state-and-rendering.md](state-and-rendering.md) for compiler interaction.

## 4. Heterogeneous Lists Need Item Types

When one list mixes layouts, such as headers, messages, and image rows, declare a type field on each item and give the virtualizer a type getter (for example `getItemType`) so each layout recycles in its own pool. Without types, a header cell can be recycled into an image cell, which causes layout thrashing, wrong measurements, and visible flicker.

- Model items as a discriminated union keyed by the type field, and switch on it in `renderItem` so each branch renders a dedicated component with narrowed props.
- Provide per-type size estimates when the virtualizer supports them; a 48-point header, a 72-point message row, and a 300-point image row should not share one estimate.
- Avoid one mega-component full of conditionals on optional fields. Separate components per type keep each row cheap and make recycling predictable.

## 5. Images in Lists

Images are usually the heaviest part of a row. Size and cache them deliberately.

- Request images near display size: about twice the rendered dimensions covers high-density screens, so a 100 by 100 point thumbnail wants roughly a 200 by 200 pixel source, ideally via server or CDN resize parameters. Full-resolution originals in rows waste memory and decoding time and are a common cause of scroll jank.
- Use an image component with memory and disk caching, placeholder support, and a recycling key tied to item identity, so a recycled cell never flashes the previous item's image. Evaluate a dedicated caching image component as a recommendation if the project only has the built-in one; adopting it needs user approval.
- Reserve the image's layout space with fixed dimensions or an aspect ratio so rows do not change height as images load. Height changes during scroll break size estimates and make the list jump.
- Compress appropriately for thumbnails. A slightly softer thumbnail that decodes instantly beats a pristine one that stalls the scroll.

## 6. Scroll Behavior Around the List

- Never store scroll position in React state to drive headers, indicators, or parallax. Use a shared value consumed by an animated style, or a ref when nothing reactive needs the value. Details in [state-and-rendering.md](state-and-rendering.md) and [animation-and-gestures.md](animation-and-gestures.md).
- Use content insets for space that changes, such as keyboard or toolbar overlap, instead of changing container padding, which forces layout recalculation. Keep the scroll indicator insets aligned with the content insets.
- Do not animate list rows with entering animations as they recycle into view; recycled rows re-enter constantly. Animate the container, or use the list's item layout animation support for genuine insert, remove, and reorder changes.

## Anti-Patterns

| Anti-pattern | Why it hurts | Instead |
|---|---|---|
| Scroll view with mapped children for a collection | Mounts everything up front; memory and mount cost grow with data | Virtualizing list, even for short collections |
| Inline object or style props created in `renderItem` | New references defeat memoization on every render | Primitive props, hoisted styles, variants derived in the item |
| Per-item callback closures | Every row re-renders when the parent does | One hoisted handler that receives the item id |
| Queries, context fan-out, or heavy formatting inside items | Item cost multiplies across the scroll window | Fetch and compute at the parent; narrow selectors in items |
| Mapping data into new item objects per render | Recycling cannot tell what changed | Stable data references; transform inside items |
| One component with conditionals for mixed layouts | Cells recycle across layouts and thrash | Item types with separate components and size estimates |
| Full-resolution images in rows | Decode and memory pressure stall scrolling | Resized sources near 2x display size, cached, with reserved space |
| Scroll position in state | A render per scroll frame | Shared value or ref |
