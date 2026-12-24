# Building it with Expo

The examples compile against Expo SDK 58. The form and the header notes were also tried on an iOS 26.5
simulator, not on Android. Read the project's `package.json` first: its SDK, router and styling
win over anything here. For another SDK, check the names in the docs of that version.

## Contents

- [Defaults worth changing](#defaults-worth-changing)
- [Tabs and stack](#tabs-and-stack)
- [Safe areas and keyboard](#safe-areas-and-keyboard)
- [Text that grows](#text-that-grows)
- [Buttons](#buttons)
- [Fields](#fields)
- [Permission at the moment of use](#permission-at-the-moment-of-use)
- [Haptics](#haptics)
- [Motion](#motion)
- [Look for these before you finish](#look-for-these-before-you-finish)

## Defaults worth changing

- `android.predictiveBackGestureEnabled` is `false` in new projects. Set it to `true` in `app.json`
  and test back on every screen.
- Remove the starter's splash logo animation, demo screens and icons.
- Lists that can grow use `FlatList` or `SectionList`, not `ScrollView` with `.map()`.

## Tabs and stack

```tsx
import { Stack } from 'expo-router';
import { NativeTabs } from 'expo-router/native-tabs';

export function TabsLayout() {
  return (
    <NativeTabs>
      <NativeTabs.Trigger name="(library)">
        <NativeTabs.Trigger.Icon sf={{ default: 'book', selected: 'book.fill' }} md="menu_book" />
        <NativeTabs.Trigger.Label>Library</NativeTabs.Trigger.Label>
      </NativeTabs.Trigger>
      <NativeTabs.Trigger name="(notes)">
        <NativeTabs.Trigger.Icon sf="note.text" md="description" />
        <NativeTabs.Trigger.Label>Notes</NativeTabs.Trigger.Label>
      </NativeTabs.Trigger>
    </NativeTabs>
  );
}

export function LibraryLayout() {
  return (
    <Stack>
      <Stack.Screen name="index" options={{ title: 'Library', headerLargeTitleEnabled: true }} />
      <Stack.Screen name="[id]" options={{ title: '' }} />
      <Stack.Screen
        name="filters"
        options={{
          title: 'Filters',
          presentation: 'formSheet',
          sheetAllowedDetents: 'fitToContents',
          sheetGrabberVisible: true,
        }}
      />
    </Stack>
  );
}
```

In a project these are the default exports of `_layout.tsx` files. Four things to know:

- **Each tab has its own `Stack`**, so it keeps its place. A detail screen used from several tabs goes
  in a shared group such as `(library,notes)/item/[id].tsx`. Set an `anchor` for each group in
  `unstable_settings`, so that links open it with a list behind.
- **On Android a `formSheet` shows no header**: `title` and header buttons do not appear, and a stack
  inside it is not supported. Draw the title and the Close button in the sheet's content.
- **On iOS 26, `headerStyle.backgroundColor` hides the large title.** To colour the screen, set
  `contentStyle.backgroundColor` and leave the header alone. The title face goes in
  `headerLargeTitleStyle.fontFamily` and `headerTitleStyle.fontFamily`.
- **Native tabs handle the bottom inset**: on Android for the whole screen, on iOS for the first
  `ScrollView`. For anything fixed above the tab bar, such as an Undo message, use `SafeAreaView` from
  `react-native-screens/experimental` with `edges={{ bottom: true }}`. Do not guess the bar's height.

## Safe areas and keyboard

For a form with several fields, add `react-native-keyboard-controller` with `npx expo install` and put
its `KeyboardProvider` around the root layout.

```tsx
import type { ReactNode } from 'react';
import { View, type ColorValue } from 'react-native';
import { KeyboardAwareScrollView, KeyboardStickyView } from 'react-native-keyboard-controller';
import { useSafeAreaInsets } from 'react-native-safe-area-context';

type Props = { children: ReactNode; action: ReactNode; background: ColorValue };

export function FormScreen({ children, action, background }: Props) {
  const bottom = Math.max(useSafeAreaInsets().bottom, 16);
  return (
    <View style={{ flex: 1, backgroundColor: background }}>
      <KeyboardAwareScrollView
        contentInsetAdjustmentBehavior="automatic"
        keyboardShouldPersistTaps="handled"
        bottomOffset={136} // from the cursor: the action bar, half a field and a margin
        contentContainerStyle={{ padding: 16, gap: 24 }}>
        {children}
      </KeyboardAwareScrollView>
      <KeyboardStickyView offset={{ opened: bottom - 16 }}>
        <View style={{ padding: 16, paddingBottom: bottom, backgroundColor: background }}>{action}</View>
      </KeyboardStickyView>
    </View>
  );
}
```

- Keep `contentInsetAdjustmentBehavior="automatic"`. Without it the first lines start under the header.
- The `opened` offset removes the home indicator space while the keyboard is up. Without it there is a
  dead gap under the button.
- For one or two fields, `KeyboardAvoidingView` with `behavior="padding"` is enough. Set it on both
  platforms: Android apps are edge to edge, so the window does not shrink for the keyboard.
- Open the last field with the keyboard up and look at it. This does not show in a web preview.

## Text that grows

```tsx
import { Text, type TextProps } from 'react-native';

const styles = {
  title: { ramp: 'title1', fontSize: 28, lineHeight: 34, fontWeight: '700' },
  headline: { ramp: 'headline', fontSize: 17, lineHeight: 22, fontWeight: '600' },
  body: { ramp: 'body', fontSize: 17, lineHeight: 24, fontWeight: '400' },
  caption: { ramp: 'footnote', fontSize: 13, lineHeight: 18, fontWeight: '400' },
} as const;

export function AppText({ kind = 'body', style, ...props }: TextProps & { kind?: keyof typeof styles }) {
  const { ramp, ...font } = styles[kind];
  return <Text {...props} dynamicTypeRamp={ramp} style={[font, style]} />;
}
```

Every string goes through this component. Never set `allowFontScaling={false}`. Use
`maxFontSizeMultiplier` only on bars and badges that cannot wrap, and `minHeight` instead of `height`
on anything that holds text.

## Buttons

```tsx
import { Platform, Pressable, type PressableProps } from 'react-native';

export function Button({ label, busy, ...props }: PressableProps & { label: string; busy?: boolean }) {
  return (
    <Pressable
      {...props}
      disabled={busy || props.disabled}
      accessibilityRole="button"
      accessibilityLabel={label}
      accessibilityState={{ busy: !!busy, disabled: !!(busy || props.disabled) }}
      android_ripple={{ color: 'rgba(255,255,255,0.24)' }}
      style={({ pressed }) => ({
        minHeight: Platform.OS === 'ios' ? 44 : 48,
        justifyContent: 'center',
        transform: [{ scale: Platform.OS === 'ios' && pressed ? 0.97 : 1 }],
      })}
    />
  );
}
```

A 24 pt icon needs `hitSlop={12}` to reach 48, and enough space so that areas do not overlap.

## Fields

```tsx
import { TextInput } from 'react-native';

export const EmailField = () => (
  <TextInput inputMode="email" autoComplete="email" autoCapitalize="none" autoCorrect={false}
    enterKeyHint="next" submitBehavior="submit" accessibilityLabel="Email" />
);
export const PhoneField = () => (
  <TextInput inputMode="tel" autoComplete="tel" accessibilityLabel="Phone" />
);
export const CodeField = () => (
  <TextInput inputMode="numeric" autoComplete="one-time-code" accessibilityLabel="Code" />
);
```

`autoComplete` works on both platforms. Do not set `textContentType` as well. Move focus to the next
field in `onSubmitEditing`.

## Permission at the moment of use

```tsx
import * as Notifications from 'expo-notifications';
import { Linking } from 'react-native';

export async function turnOnReminder(): Promise<'on' | 'off' | 'blocked'> {
  const current = await Notifications.getPermissionsAsync();
  if (current.granted) return 'on';
  if (!current.canAskAgain) return 'blocked';
  return (await Notifications.requestPermissionsAsync()).granted ? 'on' : 'off';
}

export const openAppSettings = () => Linking.openSettings();
```

Call it from the switch or button that needs it. On `blocked`, explain it in place and offer
`openAppSettings`. On Android, create a channel with a clear name before the first request.

## Haptics

```tsx
import * as Haptics from 'expo-haptics';
import { Platform } from 'react-native';

export function confirmHaptic(ok: boolean) {
  if (Platform.OS === 'android') {
    const { Confirm, Reject } = Haptics.AndroidHaptics;
    return Haptics.performAndroidHapticsAsync(ok ? Confirm : Reject);
  }
  const { Success, Error } = Haptics.NotificationFeedbackType;
  return Haptics.notificationAsync(ok ? Success : Error);
}
```

Call it when the result arrives, not when the button is pressed.

## Motion

- Reanimated on the UI thread. No `useNativeDriver: false`, no React state driven by `onScroll`.
- `useReducedMotion()` decides between travel and a short fade.
- No entering animation inside list rows: recycled rows play it again while scrolling.

## Look for these before you finish

```sh
rg -n 'paddingTop: [4-6][0-9]\b' src                     # guessed safe area
rg -n 'allowFontScaling=\{false\}' src                   # text that cannot grow
rg -n 'Alert\.alert' src                                 # only for what cannot be undone
rg -n '#(6366F1|7C3AED|8B5CF6)' -i src                   # the default purple
rg -n '#[0-9a-f]{6}' -i src/app                          # colours outside the theme
rg -n 'useNativeDriver: false|textContentType' src
rg -lU '<ScrollView[\s\S]*\.map\(' src                   # is the list short and fixed?
rg -n 'requestPermissionsAsync' src                      # never from an effect on launch
```

A match is a place to look, not always a mistake.
