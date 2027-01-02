# Animation and Gestures

Rulebook for adding or fixing motion in React Native. Read it before animating anything. The frequency and purpose gate below is a summary applied at implementation level; its canonical treatment belongs to `interaction-design`. Library names are recommendations to evaluate against what the project already uses; adding a dependency requires explicit user approval.

Mobile motion has three facts the web does not: there is no hover, so affordances live in press and position; there are two runtimes, the JavaScript runtime where React renders and the UI runtime where worklets run each frame, and motion that touches the JavaScript runtime stutters whenever the app does anything else; and the user's finger is on the element, so tracking, interruptibility, and velocity handoff are the baseline, not polish.

## 1. The Gate: Should This Animate at All?

Decide by frequency first. Motion repeated all day is a tax; motion seen rarely can carry delight.

| Frequency | Decision |
|---|---|
| 100 or more times a day: tab switches, keyboard appearance, scrolling, settings toggles | No animation. Platform default or nothing. Stop here. |
| Tens of times a day: press feedback, list navigation, row selection | Near-imperceptible only, under about 150 milliseconds, or nothing |
| Occasional: sheets, modals, toasts, onboarding steps | Standard animation |
| Rare or first-time: success states, empty-state illustration, celebration | The delight budget lives here |

Then name the purpose in one word: feedback, spatial consistency, state indication, preventing a jarring change, explanation, or delight, with delight allowed only at the rare tier. If no purpose can be named, do not build the animation; offer the instant state change instead. Data the user is reading or acting on should not move for style.

## 2. Cheapest Tool That Works

Walk from cheapest to most powerful and stop at the first fit. Reach for a shared value only when the value is continuous or interruptible; a two-state toggle does not need a worklet.

| Need | Tool |
|---|---|
| State-driven change with no gesture: press, toggle, color, a value flipping | Declarative transition on the style, where the animation library supports it |
| Loop, multi-stage sequence, or plays on mount with no state change | Declarative keyframe animation |
| Element mounting, unmounting, or a list reflowing | Layout animations for entering, exiting, and item layout |
| Anything a finger touches, or anything derived from scroll | Shared value plus gesture plus animated style, on the UI thread |
| Screen to screen | Native navigator options; never hand-rolled |
| Sheet that is its own screen | Native form-sheet presentation |
| Pull to refresh | The platform refresh control; hand-roll only for a signature interaction |
| UI that tracks the keyboard | A keyboard-tracking library evaluated as a recommendation, reading real keyboard position on the UI thread |
| Vector illustration or celebration | An illustration animation player, for illustration only, never for UI state |
| Very large animated scene or freeform drawing | A canvas renderer evaluated as a recommendation, when the view hierarchy itself is the bottleneck |

For gesture and scroll motion, prefer a worklet-based animation library such as Reanimated with a gesture library such as Gesture Handler, evaluated as recommendations if absent. The core animated API cannot run gesture logic on the UI thread, and its native driver already restricts properties to transform and opacity. Keep the project's existing animation stack when it can do the job; do not fork a second motion system for one interaction, and extend existing duration and easing tokens instead of inventing parallel values.

## 3. Properties

- Animate `transform` and `opacity`. They composite without layout. Animating `width`, `height`, `margin`, `padding`, `flex`, `top`, `left`, or `gap` re-runs layout for the node and its siblings on every frame.
- Documented exception: an absolutely positioned element with no children, such as a tab indicator pill or a progress fill, is out of flow, so animating its `width` harms nothing and preserves corner radius that a horizontal scale would distort.
- Never enter from `scale(0)`. Start around `scale(0.9)` to `scale(0.97)` with `opacity: 0`; nothing physical appears from nothing.
- Transform order matters: translate before scale unless the multiplication is intended, because a later translate gets scaled by an earlier scale.
- Do not animate blur intensity or Android elevation; both re-render expensive effects per frame. Crossfade the opacity of a pre-rendered, pre-shadowed layer instead.
- Percentage translates are relative to the element's own size, so translating a sheet by `100%` moves it by its own height whatever its content. Prefer percentages over hardcoded distances.
- Derive linked values from one source: an overlay's opacity, a background scale, and a sheet's position all derive from the same progress value, so they cannot drift apart when interrupted or reversed. Use a derived value for computation from another shared value; reserve animated reactions for side effects such as haptics at a threshold.

## 4. Spring or Timing, With Starting Values

If a finger dragged, flung, or released the element, use a spring seeded with the release velocity. Press feedback is a discrete state change and uses timing. Everything else uses timing unless it must be interruptible mid-flight.

Springs in the duration and damping-ratio form, where a damping ratio of `1` settles without overshoot and lower values bounce:

| Interaction | Starting config |
|---|---|
| Default settle, no overshoot | `{ duration: 400, dampingRatio: 1 }` |
| Reposition or snap back after a drag | `{ duration: 400, dampingRatio: 0.8, velocity }` |
| Sheet or drawer | `{ duration: 300, dampingRatio: 0.8, velocity }` |
| Must not pass a hard edge | Add overshoot clamping |

Bounce belongs only where the gesture carried momentum. Overshoot on a card that was flicked feels physical; overshoot on a menu that faded in feels wrong. Keep bounce modest, roughly the `0.8` damping-ratio neighborhood for sheets and repositioning, and remember smaller elements need relatively more bounce to read the same.

Timing curves: entering and exiting use a strong ease-out; movement on screen uses ease-in-out; constant motion uses linear. Never ease-in on interface elements, because it delays the exact moment the user is watching. Concrete starting curves:

```js
const EASE_OUT = [0.23, 1, 0.32, 1] // strong ease-out for interface motion
const EASE_IN_OUT = [0.77, 0, 0.175, 1] // on-screen movement
const EASE_SHEET = [0.32, 0.72, 0, 1] // sheet-style settle curve
```

Durations: press feedback 100 to 150 milliseconds; toggles, chips, and small state changes 150 to 200 milliseconds; sheets and drawers a spring with roughly 300 milliseconds perceived; screen transitions the platform default, not overridden. Interface animation generally stays under 300 milliseconds; platform navigation transitions are longer, so match the platform there and be faster everywhere else.

## 5. Tracking, Release, and Interruptibility

A gesture has two phases, and mixing them is the most common cause of motion that feels wrong.

- **Track phase, finger down:** position maps one-to-one to the finger, respecting where the element was grabbed. No easing, no duration, no spring; a spring during tracking makes the element trail behind the finger. Write the transform directly on the dragged element, never through state or a parent value that forces descendant recalculation.
- **Release phase, finger up:** physics finishes the motion. Seed the spring with the release velocity so there is no seam between dragging and animating; a fixed-duration ease makes every fling land identically and reads as fake.
- **Dismiss on distance or velocity.** Passing roughly 40 to 50 percent of travel dismisses, and so does a fast flick over a short distance, as a starting point around 500 points per second. The flick must point the way the element is going; a quick flick back cancels even past the distance threshold. A finger that rested before lifting has zero velocity, so ignore stale velocity older than about 50 milliseconds.
- **Project momentum for snap decisions.** Choose the snap target nearest where the gesture is heading, not nearest the release point, then hand off velocity to the spring. A standard projection is `current + (velocity / 1000) * d / (1 - d)` with deceleration `d` around `0.998` for scroll-like feel and `0.99` for snappier behavior.
- **Rubber-band at boundaries.** Dragging past an edge moves the element a fraction of the distance, with resistance growing as overshoot grows, instead of stopping dead. A hard stop reads as frozen; resistance communicates the boundary physically.
- **Everything a finger can touch is interruptible.** The user can catch a closing sheet mid-flight and drag it back. Springs retarget from the current on-screen value carrying current velocity; keyframe animations restart from zero and cannot be caught, so never use keyframes on gesture-driven elements. On grab, start from the live presentation value, not the logical target, or the element jumps.
- **Exit along the entrance path**, slightly faster than the entrance. A toast that slides up from the bottom dismisses downward.
- **A cancelled gesture is not a release.** When the system takes over, for example to scroll, return to rest and skip dismissal tests.
- **Hold gestures are asymmetric.** Progress during a hold is linear, because it visualizes time passing; release before completion snaps back fast with ease-out. Fire the action from a timer started on press, not from an animation-completion callback.

## 6. Keep Work Off the JavaScript Thread

- Never call state setters from gesture or scroll handlers. One render per frame is the single biggest source of jank; shared values feeding animated styles re-render nothing.
- Never schedule work back to the JavaScript runtime per frame from an update handler. Hop back at discrete moments: release, commit, or a threshold crossing observed by a reaction.
- Never read or write a shared value during render. A read is a stale snapshot; a write fires mid-reconciliation and replays on unrelated re-renders. Touch shared values in worklets, handlers, and effects.
- Use the `.get()` and `.set()` access form for shared values, including functional updates through `set`, because direct property access is the form the React Compiler cannot see through. See [state-and-rendering.md](state-and-rendering.md).
- Functions called from a worklet must be marked as worklets where the library requires it; a missing marker can pass in debugging and throw on device.
- For animated press states, drive scale and opacity from a gesture detector and shared values on the UI thread rather than press callbacks that round-trip through JavaScript. Store the pressed fact as ground truth and derive scale by interpolation, for example pressed `0` to `1` mapping to scale `1` to `0.95` or `0.97`.

## 7. Press Feedback and Haptics

- Feedback on press-in, commit on press-out. Scale to about `0.97` within 100 to 150 milliseconds, taking label and icons with it so the control reads as physical.
- Touch targets meet platform minimums, 44 points on iOS and 48 density-independent pixels on Android, extended with hit slop when the visual is smaller.
- Haptics are a sense the web lacks; used sparingly they make an interface feel considered, used everywhere users disable them. Fire one haptic per semantic event: selection feedback when a value ticks past a step, light impact when something snaps home or a detent catches, medium impact for a heavy landing or destructive commit, success or error notification for operation outcomes.
- A haptic lands in the same frame as its visual cause, at the moment the detent catches, not when the animation finishes. Never fire per frame, on scroll, or on entrances the user did not cause.
- A haptic is never the only feedback. Many users disable haptics system-wide and some hardware renders them weakly; the visual must stand alone. Evaluate a haptics library as a recommendation if the project lacks one, subject to user approval.

## 8. Reduced Motion and Text Scaling

Reduced motion ships with the animation. It means fewer and gentler, not zero feedback: keep opacity and color changes that explain a state change, drop translation, scale, parallax, and overshoot, and turn screen transitions into fades. Direct manipulation tracking stays, because the user produces that motion; what reduces is momentum flings, bounce, and decorative motion around the gesture. Stop decorative loops rather than shortening them.

Respect text scaling in motion: heights measured at default type size are wrong at large sizes, so measure with layout callbacks or animate transforms instead of fixed heights. See [navigation-and-native-ui.md](navigation-and-native-ui.md) for measurement.

## Anti-Patterns

| Anti-pattern | Instead |
|---|---|
| Animating a 100-times-a-day action | No animation; platform default |
| Purpose cannot be named | Instant state change, no motion code |
| Shared value and worklet for a two-state toggle | Declarative transition |
| Animating layout properties | `transform` and `opacity`, with the childless absolute exception |
| Entrance from `scale(0)` | `scale(0.9)` to `scale(0.97)` with opacity |
| Ease-in on interface motion | Strong ease-out curve |
| Spring trailing the finger during tracking | One-to-one tracking; spring only on release |
| Distance-only dismissal | Distance or velocity, flick direction checked |
| Keyframes on anything a finger can grab | Springs that retarget from the live value |
| State updates or JavaScript hops per frame | Shared values; hop back at release or commit |
| Reading or writing shared values in render | Access in worklets, handlers, and effects |
| Haptic per frame or as sole feedback | One per semantic event, paired with a visual |
| Judging feel in a simulator or development build | Release build on the slowest supported device |
