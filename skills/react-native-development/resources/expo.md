# Expo

Expo-only mechanisms for React Native projects. This resource applies only when setup detection shows the project actually uses Expo, confirmed from its manifests and app configuration; in a bare React Native project, stop here and let the neutral resources govern. Nothing in this resource is a reason to migrate a project to Expo. Adding or upgrading a dependency, adding a config plugin, regenerating native projects, or changing native configuration is a recommendation that requires explicit user approval for that specific change before it happens, because each of those changes the native binary and can invalidate the build the team is testing. General navigation and chrome decisions live in [navigation-and-native-ui.md](navigation-and-native-ui.md), and motion decisions live in [animation-and-gestures.md](animation-and-gestures.md); this resource covers only how Expo exposes those mechanisms.

## 1. Expo Router Native Stack Options

When the project routes with Expo Router, its `Stack` navigator is backed by the platform native stack, so screen transitions, swipe-back gestures, headers, and modal presentation come from the operating system rather than from JavaScript animation. Configure that behavior through screen options instead of rebuilding it in components.

- Set shared behavior once in the layout's `screenOptions`, and per-screen differences in each screen's `options`. Title, header visibility and transparency, header blur, search bar options, gesture enablement, and the transition `animation` style all belong there.
- Keep the platform default transition for ordinary pushes. Override `animation` only for a named reason, such as a fade for a context switch that is not a hierarchy step, and never hand-roll a push, pop, or modal animation that the navigator already owns.
- Prefer native header options over a custom header component. A custom header has to re-earn safe areas, scroll-edge appearance, blur, and large-title collapse, and usually loses at least one of them.
- Treat options that only one platform implements as platform-scoped, not as broken on the other platform. Check the installed SDK version's behavior on both platforms before promising parity, because option support moves between SDK releases.

```tsx
import { Stack } from 'expo-router'

export default function Layout() {
  return (
    <Stack
      screenOptions={{
        headerBackButtonDisplayMode: 'minimal',
      }}
    >
      <Stack.Screen name="index" options={{ title: 'Overview' }} />
      <Stack.Screen name="details" options={{ title: 'Details' }} />
    </Stack>
  )
}
```

## 2. Form-Sheet Presentation

A sheet that is its own route should be presented by the navigator, not built as an overlay view with drag handling. In Expo Router, declaring `presentation: 'formSheet'` in a screen's options presents that route with the platform sheet presentation, which brings swipe-to-dismiss, detents, keyboard avoidance, focus handling, and accessibility behavior with it.

- Constrain the sheet with `sheetAllowedDetents`, for example `'fitToContents'` for a short confirmation or an array of height fractions when the content genuinely needs staged heights. More detents than the content needs is a gesture puzzle, not flexibility.
- Show the grabber with `sheetGrabberVisible` when the sheet is draggable between detents or dismissible by drag, so the affordance is visible rather than discovered by accident.
- Keep the sheet's content scrollable only when it must be, and check the interaction between content scrolling and sheet dragging on device; that boundary is where form sheets feel wrong first.
- Verify presentation on Android separately. Sheet detents and appearance are platform behaviors, and an option tuned on iOS does not guarantee the same resting heights or dismissal feel elsewhere.
- Reserve a JavaScript bottom-sheet implementation for interactions the native presentation cannot express, such as a persistent expanding mini-player, and name that reason before recommending the extra dependency.

## 3. Native Tabs

When the project uses Expo Router and native feel matters for the tab bar, prefer its native tabs over a JavaScript-drawn tab bar. The native tab bar carries platform appearance, scroll-to-top on re-tap, safe-area handling, and accessibility behavior that a custom bar has to reconstruct.

- Native tabs are imported from the router's unstable native-tabs entry point, `expo-router/unstable-native-tabs`. The `unstable` marker is information: the API can change between SDK versions, so match code to the installed SDK and re-verify tab behavior after every SDK upgrade instead of assuming the previous shape survived.
- Declare each tab as a trigger with a label and platform icons, using the `sf` icon name for iOS and the `md` icon name for Android, so each platform shows its own symbol set rather than a stretched compromise.

```tsx
import { NativeTabs } from 'expo-router/unstable-native-tabs'

export default function TabLayout() {
  return (
    <NativeTabs>
      <NativeTabs.Trigger name="index">
        <NativeTabs.Trigger.Label>Overview</NativeTabs.Trigger.Label>
        <NativeTabs.Trigger.Icon sf="house.fill" md="home" />
      </NativeTabs.Trigger>
      <NativeTabs.Trigger name="profile">
        <NativeTabs.Trigger.Label>Profile</NativeTabs.Trigger.Label>
        <NativeTabs.Trigger.Icon sf="person.fill" md="person" />
      </NativeTabs.Trigger>
    </NativeTabs>
  )
}
```

- On iOS, native tabs automatically adjust content insets on the first scroll view at the root of each tab screen, so content rests correctly and scrolls under the translucent tab bar. If a screen manages its own insets, disable that automatic adjustment on its trigger with `disableAutomaticContentInsets` rather than compensating with padding that double-counts the inset.
- Tabs are peers. Do not add a slide transition between tab screens; the platform default is the correct motion for switching context.
- Accept the trade explicitly: a native tab bar limits custom tab-bar design. If the design truly requires a bespoke bar, that is a product decision to weigh against native behavior, not a styling detail to force onto the native component.

## 4. Link Menus and Previews

Expo Router's `Link` component can attach native context menus and press-and-hold previews to a navigation target on iOS through its `Link.Menu` and `Link.Preview` parts. A long press then offers the platform menu and a peek at the destination, instead of a JavaScript imitation of either.

- Use a menu when a row or card has a small set of secondary actions, such as share, rename, or delete, and keep destructive actions marked destructive so the platform styles and orders them correctly.
- Use a preview when seeing the destination before committing to it helps the decision, such as opening a detail screen from a list. The preview is a peek, not a second copy of the screen to maintain.
- Keep the ordinary tap path complete without the menu. Menus and previews are accelerators; every action they offer must also be reachable through normal navigation, because the mechanism is iOS-only and long press is undiscoverable for many users.
- Do not rebuild context menus or previews in JavaScript for the other platform to chase parity. Ship the native behavior where the platform offers it and a clear tap path everywhere.

## 5. Large-Title Headers

For top-level screens with a clear title, enable the native large title through the stack screen option `headerLargeTitleEnabled` and let the platform collapse it into the compact header as content scrolls. The older `headerLargeTitle` option name is deprecated; do not introduce it in new code.

- Large titles are an iOS behavior. On Android the same screen keeps its standard header, so design the title and any header actions to work at compact size first.
- The collapse is driven by the screen's root scroll view. If the large title does not collapse, check that the scrollable content is the first scroll view the navigator can see and that automatic content inset adjustment has not been disabled, before reaching for a scroll-driven custom header.
- Pair large titles with native search bar options when the screen is a searchable list, rather than placing a custom search field under a custom header.
- Reserve large titles for root and section screens. Detail screens pushed onto the stack usually read better with a compact title, and a large title on every screen flattens the hierarchy it is meant to express.

## 6. Config Plugins for Fonts

Fonts that the interface depends on should be embedded at build time through the `expo-font` config plugin in the app configuration, rather than loaded at runtime behind a loading gate. Embedded fonts are available on first render, so there is no blank or fallback-font flash and no splash-screen hold while font files load.

```json
{
  "expo": {
    "plugins": [
      [
        "expo-font",
        {
          "fonts": ["./assets/fonts/BrandSans-Regular.otf", "./assets/fonts/BrandSans-Bold.otf"]
        }
      ]
    ]
  }
}
```

- Reference the embedded font by the family name the platform registers for it, and confirm that name on device; a mismatch falls back silently to a system font, which reads as a design bug rather than an error.
- Adding or changing the plugin entry is a native configuration change. It takes effect only in a newly built native binary, never through a JavaScript-only update, and it requires explicit user approval like any other native change.
- Runtime font loading still has a place for fonts that are genuinely optional or user-supplied. The rule is about the interface's own typeface: it should not gate first render.
- The same pattern generalizes to other config plugins: they declare native changes in app configuration so the native projects can be regenerated from it. Prefer a maintained plugin over hand-edited native files when the project regenerates its native projects, because hand edits are lost on regeneration; when the project maintains native files directly, follow its existing convention instead of introducing a plugin unasked.

## 7. SDK-Matched Dependency Versions

Expo SDK releases pin a tested set of native module versions, and the JavaScript and native halves of those modules must agree. A version that is merely the newest in the registry can be ahead of, or behind, what the project's SDK and native binary contain.

- When recommending that a dependency be added or upgraded, recommend the version matched to the project's Expo SDK, resolved through Expo's SDK-aware version resolution, rather than the latest published version. State the SDK version the recommendation was matched against.
- Treat a mismatch between the JavaScript package version and the native code in the binary as a defect even when nothing has crashed yet. It surfaces later as a missing native module, a dead gesture, or behavior that differs between builds.
- Upgrading the SDK itself is a project decision with its own verification pass, not a side effect of adding a feature. Recommend it explicitly, with the approval gate, and re-check unstable APIs such as native tabs after the upgrade.
- In a monorepo, native dependencies still have to be declared where the app package can autolink them, at one version across packages; the checklist in the core skill applies unchanged.

## 8. Setup Failures That Silently Break Motion

When motion or gestures simply do not run in an Expo project, check setup before touching animation values. These failures are quiet: the screen renders, nothing throws in the obvious place, and the interaction is dead or capped.

- **Gesture root missing.** The gesture-handler root view must wrap the app. Without it, gestures do nothing and no error explains why.
- **Worklets transform not applied.** In an Expo project, the Expo Babel preset configures the worklets plugin automatically; a custom Babel configuration that replaces that preset, or reorders plugins so the worklets plugin is no longer applied correctly, breaks worklet creation at runtime. Prefer extending the preset over replacing it, and treat Babel configuration changes as build changes that need approval and a fresh verification pass.
- **Version skew against the SDK.** Animation, gesture, worklet, and router packages whose versions do not match the project's SDK can leave the JavaScript and native halves disagreeing, which presents as gestures that never fire or animations that never start. Compare installed versions against the SDK's matched set before debugging gesture code.
- **New Architecture disabled.** Current major versions of the animation library require the New Architecture. A project still on the old architecture can render screens while motion fails; confirm the architecture setting in app configuration instead of assuming the default.
- **Stale native binary.** Adding a native dependency or a config plugin changes only configuration and JavaScript until the native binary is rebuilt. Testing against an older binary makes the change look like a no-op or a missing module. Name the binary being tested in every verification report.
- **Expo Go used as evidence.** Expo Go contains a fixed set of native modules and none of the project's config-plugin changes, and its performance does not represent a release build. Use it for quick layout checks if at all; judge feel, gesture tracking, and frame rate in a development or release build on real hardware.
- **Frame rate capped on high-refresh displays.** On ProMotion iPhones, third-party animation is capped at 60 frames per second unless the `CADisableMinimumFrameDurationOnPhone` key is set in the iOS info plist through app configuration. Recent SDK versions set it by default; verify it is present rather than assuming, and remember that enabling it halves the frame budget, which is another reason per-frame work belongs on the UI thread.

## Verification

Done for an Expo-specific change means the mechanism was verified in a build that actually contains it: the report names the SDK version, the build type, the device, and the OS version; native stack, sheet, tab, menu, and large-title behavior were exercised on each platform the project supports, including the platform where an option does not apply; embedded fonts render in the intended family on first launch; and installed native dependency versions match the SDK's set. If only Expo Go or a simulator was available, say so and mark native behavior and feel as not verified.
