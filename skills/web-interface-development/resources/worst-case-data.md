# Worst-Case Data

Pass for the data a screen will actually meet, run before calling it done. Interfaces are usually built against kind demo values: names that fit one line, counts that never need a separator, every optional field filled in. Real data is a long hyphenated name, a one-letter name, a missing role, a count of exactly one, an empty list, a badge label that doubled in translation. Read this resource, map every rendered value, put the plausible worst case for each field through the screen, and report what breaks. The worst case is plausible or schema-backed, never nonsense: a string of repeated characters or a name thousands of characters long proves nothing, and whoever owns the design will rightly dismiss it. Every value here is something a real user could produce, or the longest value the system actually accepts.

## 1. Map the Surface and Its Limits

List every value the screen renders, with its source, its type, its limit, and whether it is optional. Count the easily missed values as fields too: header counts, relative timestamps, badge and status wording, data-driven button labels, tooltips, avatars, and the collection itself, whose length is also data.

- Find each limit where it is enforced: validation schema, database column, API contract, form maximum length. Where the layers disagree, a short form limit saving into a long column, the longer value will arrive eventually through an import or the API, and the screen owes it a layout.
- Where no limit exists, that absence is a finding in itself. Report it, and test with a long but believable value rather than an absurd one.
- Change the data, not the component, to produce a break. Worst cases enter through the same boundary demo data uses, the fixture, the stub, the props, so the test exercises the component as built. Hand-editing markup or styles to force a failure tests the edit, not the screen.
- One dataset carries many failures at once, mixed across rows the way real data mixes them: the first row holds the long name, the second the long email, the third the one-letter name. The first rows matter most because they are what is on screen. Stacking every extreme into a single row hides which value caused which break.

## 2. People and Names

| Value shape | What it breaks |
|---|---|
| Long hyphenated name with diacritics, such as `Alexandra Konstantinopoulou-Harrington` | Wraps to two lines; the hyphen is a break point; single-line rows overflow |
| Long name with a generational suffix | Naive first-and-last initials pick up the suffix instead of the family name |
| Two-letter and one-letter names | Mostly empty name column; tiny click target when the name is the link; single-character initials |
| Leading accented capital | Uppercase and sorting logic; initials that repeat the accent |
| Stacked diacritics, as in Vietnamese names | Glyphs clipped by tight line height combined with hidden overflow |
| Name in a script without spaces, such as CJK | Word-splitting initials find one word; line breaking behaves differently |
| Right-to-left name | Punctuation and icons land on the wrong side without direction handling |
| Apostrophes and accents in one name | Escaping, initials, and search matching |
| Lowercase name particles between given and family names | Initials and family-name sorting pick the particle |
| All-lowercase name | Initials that stay lowercase if not normalized |
| Emoji-first name, including joined emoji sequences | Slicing by code unit returns half a character or splits the sequence |
| Leading, trailing, and repeated spaces | Initials from empty words; odd gaps in the row |
| No name at all, only an email or handle | The screen must fall back to something intentional |

## 3. Identifiers, Labels, and Copy From Data

Unbroken strings have no spaces, so the browser has nowhere to wrap them; they are the values that push siblings off the row.

| Value shape | What it breaks |
|---|---|
| Long email at a long domain, on an example domain | Pushes the trailing action off-screen without break opportunities |
| Shortest realistic email | Layout that assumed length looks empty or misaligned |
| Plus-addressed email | Validation rejecting the plus; display truncating the meaningful part |
| Email or host with many subdomains | Domain-extraction and display logic |
| Long URL with path and query | Overflow, and end-truncation hiding the part that differs |
| UUID or hash | Monospace width; a middle-truncation candidate |
| File name with version and extension at the end | End-truncation hides exactly what distinguishes versions |
| Camera-style file name with no separators | One unbreakable token, uppercase extension included |
| Handle at both extremes, one character and maximum length | Avatar-plus-handle rows at both ends of the range |
| Long job title or role | Three lines in a slot designed for one |
| Long status text in a badge | Badge wraps to two lines or squeezes the name column |
| Long compound word with no spaces, as some languages form labels | Label overflow with no break opportunity |
| Translated label, routinely a third longer than the source | Fixed-width buttons and tabs overflow; see section 8 |
| Many tags on one item, and one very long tag | Tag rows wrapping into a wall; a single tag wider than its container |
| Empty string, whitespace only, or a placeholder title | Collapsed heading, zero-height row, orphaned separator |
| Markup, entities, and markdown syntax as literal user text | Must render as literal text, escaped once at render |
| Newline inside a single-line field | Doubled row height, or silently dropped content |
| Very long pasted description | Clamp behavior, expand affordance, and field growth |

Use example and test domains for email and URL fixtures, so a fixture never points at a real inbox or site.

## 4. Numbers, Money, and Time

| Value shape | What it breaks |
|---|---|
| Zero | Empty states, progress at zero, division by zero in percentages, plural form for zero |
| Exactly one | Pluralization: the singular form, in every locale served |
| Four digits and beyond | Thousands separators; badge and column width |
| Very large count | Compact form where precision does not matter, full form where it does |
| Large currency amount with decimals | Totals columns overflow; decimals must align |
| Negative amount | Sign placement, color logic, accounting parentheses where used |
| Floating-point residue from arithmetic | A long decimal tail rendered raw |
| Percentage beyond its bounds, above one hundred or below zero | Progress bars and meters past their tracks |
| Missing or invalid numeric value | Rendered literally as a null or not-a-number token |
| Same digits, different locale conventions | Separator and decimal marks hardcoded for one locale are wrong in another |
| Live-updating value crossing a digit boundary | Width jump and jitter without tabular figures |
| Just now, and each relative-time threshold | Zero-unit phrasing; the switch from relative to absolute |
| Future date | Direction of relative phrasing |
| Zero or epoch timestamp | Shown as a real date instead of an absent one |
| Timestamp near midnight in another time zone | A different calendar day than the user expects |
| Very long duration | Units that never roll up to the next magnitude |

## 5. Collections, Media, and States

- Collections at zero items, one item, exactly the page size, page size plus one, and a realistic huge count. Zero tests whether an empty state exists at all; one tests grids and counts that assume several; page-size boundaries expose off-by-one copy and empty final pages; a huge unpaginated collection is a performance break as well as a visual one, answered by virtualization or pagination, with the choice reported. One item far larger than the others stretches rows built for uniform heights, and identical names test whether anything besides the name distinguishes rows.
- Media missing, broken, and extreme: an avatar address that fails, no avatar at all, a panorama or a very tall image in a square slot, a transparent or dark logo on a dark background, and slow-loading media, whose space reservation belongs to [layout-stability.md](layout-stability.md). The fallback occupies the same box as the real image, with the image fitted to cover the slot at any aspect ratio.
- States in combination: loading, an error from the data source with no raw internal message shown to the user, partial data where some optional fields are filled and others are not in the same list, every status value present at once so badge widths vary side by side, a viewer without permission whose disabled actions still lay out correctly, and the current user appearing in their own list, where labels and self-directed actions differ.

## 6. Failure Signatures

Each signature names what is seen, the usual cause, and the correction. Mechanical corrections are applied; corrections that choose between legitimate designs are reported under section 10.

| What is seen | Cause | Correction |
|---|---|---|
| Avatar or icon squished into an oval or pill | Flexible child shrinking under pressure | Fixed-size boxes do not shrink; the text column yields |
| Text overflows its box instead of wrapping or truncating | Flexible child refusing to shrink below content | `min-inline-size: 0` on the text column, `minmax(0, 1fr)` in grid |
| Email or URL runs past the edge | No break opportunities in the string | `overflow-wrap: anywhere` on that element |
| Trailing action pushed off-screen or clipped | Middle content taking all the space | Middle shrinks, action does not |
| Badge wraps onto two lines | Badge allowed to shrink | No-wrap badge that does not shrink, and a decision about what yields instead |
| Avatar adrift beside a three-line name | Center alignment on rows of varying height | Top-align once text can wrap |
| Last row cut mid-glyph at a hard edge | Fixed-height container with no scroll affordance | Visible scrollbar or edge hint, and overflow chosen deliberately |
| Long word breaks mid-word in a heading | Breaking applied everywhere instead of when needed | `overflow-wrap: anywhere` breaks only when it must; mechanics in [responsive-css.md](responsive-css.md) |
| Wrong initials, suffix or broken emoji character | Splitting on spaces and slicing code units | Grapheme-cluster initials, suffixes skipped, fallback icon; see section 8 |
| Orphaned dash or empty line where an optional field was | Placeholder rendered for missing data | Omit the line, or reserve its height as a deliberate choice |
| Wrong plural at zero or one | Hardcoded plural string | Plural rules per locale; see section 8 |
| Numbers jitter, columns misalign | Proportional figures | Tabular figures, per [layout-stability.md](layout-stability.md) |
| Raw digits, decimal residue, or null tokens on screen | Value rendered without formatting or guarding | Locale formatting, and a designed rendering for missing values |
| Translated button label overflows | Fixed-width button | Width from content with a minimum, never a fixed width |
| Diacritics or tall scripts clipped top or bottom | Tight line height with hidden overflow | Looser line height, or no clipping on text boxes |
| Broken-image icon in the avatar slot | No fallback when the image fails | Fall back to initials in the same box; fit any aspect ratio |
| Truncated text with no way to read it | Ellipsis and nothing else | A route to the full value; see section 7 |
| Huge list stutters while scrolling | Every row rendered | Virtualize or paginate, and report which |
| User text renders as markup or visible entities | Wrong escaping layer | Escape once at render; never render user data as raw HTML |

## 7. Truncate, Wrap, or Clamp

Every long value forces this decision, per field, never globally, and every choice keeps a route to the full value: a detail view, an expanded state, or the value in full nearby. A tooltip alone is unreachable by touch and keyboard. Truncation clips the painting while the full text stays in the document, so assistive technology, find-in-page, and copy still get the whole value; cutting the string in script to fit is never the mechanism. The CSS mechanics live in [responsive-css.md](responsive-css.md).

- **Wrap** values the user reads whole in order to identify the item: names, and titles in a detail view. Two lines is usually fine; four signals the column is too narrow, which is a design decision to report rather than a truncation to apply silently.
- **Truncate at the end** for supporting metadata whose opening words identify it: a role, a description, a message preview.
- **Truncate in the middle** where items differ at the end: file names, paths, identifiers, emails sharing a long domain. End-truncation makes distinct items identical; keeping the suffix visible preserves the difference.
- **Clamp** multi-line previews in cards, so card heights stay predictable while the full text lives in the detail view.
- **Never truncate** numbers, amounts, dates, or anything the user compares. Those get room, wrapping their neighbors instead.

## 8. Pluralization and Formatting Through `Intl`

Formatting is locale work, and the platform already carries the rules. Hand-built separators, plural strings, and relative-time phrases are wrong for part of the audience by construction. Locale and language detection rules live in [interface-rules.md](interface-rules.md).

- Plurals come from `Intl.PluralRules` for the user's locale, selecting among that locale's plural categories, which in many languages are more than singular and other. Zero and one are tested explicitly in every locale served, and the message is chosen by category rather than concatenated around a count.
- Numbers and currency come from `Intl.NumberFormat`, with compact notation only where precision genuinely does not matter and full grouped form where it does. Dates and times come from `Intl.DateTimeFormat` in the user's time zone, and relative phrasing from `Intl.RelativeTimeFormat`, switching to an absolute date past the threshold the product chooses.
- Initials come from grapheme clusters through `Intl.Segmenter`, so accented capitals, joined emoji, and scripts without spaces survive intact. Given and family names are chosen with suffixes and lowercase particles handled, normalized to uppercase, with an icon fallback when no usable initial exists.
- User text whose direction is unknown carries `dir="auto"` so right-to-left values order their punctuation and neighboring icons correctly, and translated labels are given room to grow, roughly a third longer than the source as a planning figure, with compound words that offer no break opportunity tested explicitly.
- Escaping happens once, at render. User content is text by default; markup in a value displays as the characters the user typed, and untrusted rich HTML, where it must render at all, goes through the project's existing sanitizing mechanism per [interface-rules.md](interface-rules.md).

## 9. Check Widths and Conditions

Run the worst-case dataset through the screen under each condition the product supports, and say which were actually observed and which were reasoned from the CSS.

- The component's real container width first: a list designed full-page behaves differently in a narrow sidebar, and the container it ships in is the primary test.
- A narrow phone width, with 320 CSS pixels as the reference floor, where every overflow above arrives at once.
- The widest layout supported, where lines grow too long to read and content strands on one side.
- Browser zoom at 200 percent, or a raised root font size, because text grows and fixed boxes do not; fixed heights clip, and fluid scales must still enlarge, per [responsive-css.md](responsive-css.md).
- Dark mode where supported: hardcoded colors, invisible borders, and logos that vanish on the dark background.
- Right-to-left layout where supported: icon direction, chevrons, padding, and the order of trailing actions mirror, while values that must not mirror, such as media controls or charts, are checked individually.
- A coarse pointer with no hover, where hover-revealed actions must be visible or reachable another way, per [mobile-web.md](mobile-web.md).

## 10. Fixtures, Reporting, and Design Decisions

- Worst-case fixtures are development-only and never ship to production. They live behind the project's development environment, a prototype route, or a data switch at the fixture boundary, shaped exactly like the real data so the component cannot tell the difference. Empty, one, and huge are separate states alongside the mixed worst case, not skipped because they do not fit a single dataset. Keeping the fixture afterward, as the regression case for the next person who touches the screen, follows the project's conventions.
- Report what broke before redesigning anything. Some breaks have one mechanical correction, a shrink rule, a break opportunity, a plural category, and those are fixed in the pass. Others are design decisions with more than one right answer: truncate or wrap this field, omit the empty role or reserve its line, paginate or virtualize the huge list. Those are reported for the owner to decide, each with a recommendation and its reason, and never redesigned silently in the name of robustness.
- A complete report names, per break, the field, the worst-case value that caused it, what happens on screen, and the correction or the decision needed, ordered worst first: content unreadable or an action unreachable, then readable but visibly wrong, then fragile, fine now and one realistic step from breaking, such as a missing limit or a missing fallback. It also lists what held up, which shows the test was real and tells the next editor what not to touch.
- After any fix, run every state again, including the ordinary demo data: a correction for the worst case must not regress the common case.

## Anti-Patterns

| Anti-pattern | Why it hurts | Instead |
|---|---|---|
| Nonsense worst cases no user could produce | Dismissed as impossible; real breaks ship | Plausible values, or the actual enforced limit |
| Editing markup or styles to force a break | Tests the edit, not the component | Worst case enters through the data boundary |
| Every extreme stacked into one row | Cause of each break becomes unreadable | Failures mixed across rows, as real data mixes them |
| Testing only long text | Short, missing, zero, and one break differently | The full catalog: short, absent, zero, one, huge |
| Fixture or data switch reachable in production | Test data in front of real users | Development-only gating, always |
| Truncating numbers, amounts, or dates | The compared value becomes unreadable | Give compared values room; wrap neighbors |
| Ellipsis with no route to the full value | Information exists but cannot be reached | Detail view, expansion, or full value nearby |
| Cutting strings in script to fit | Assistive technology and copy lose the value | Clip the painting; keep full text in the document |
| Hardcoded plural, separator, or date format | Wrong in other locales by construction | `Intl` plural rules and formatters |
| Initials by splitting and slicing code units | Suffixes, particles, and emoji produce wrong or broken glyphs | Grapheme clusters, suffix handling, icon fallback |
| Checking only the design width | Sidebar, phone, zoom, and RTL breaks ship | Real container, 320px, widest, 200 percent zoom, dark, RTL |
| Silently redesigning a design decision | Robustness becomes unreviewed design change | Report the decision with a recommendation |
