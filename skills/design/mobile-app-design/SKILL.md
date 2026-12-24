---
name: mobile-app-design
description: Use when designing, building, restyling or reviewing an iOS or Android app, or a screen, flow or component of one, in Expo, React Native or native code, when an app looks generic, AI-made or like a website in a wrapper, or before submitting an app to the App Store or Google Play.
---

# Mobile app design

A good app feels at home on the phone it runs on, and could only be this app. Navigation, controls
and gestures follow the system. Colour, words, pictures and one signature element belong to the
product.

The user's word and their own design rules come first. Where they conflict with this skill, follow
them. The rules hold for any technology. The code examples use Expo.

This is for apps. Websites, also when seen on a phone, follow other rules.

## 1. Decide before you build

Write these four down, in a few lines each:

1. **Person and task.** Who opens the app, where, and what they came to do. That task is the first
   screen.
2. **Screen map.** Every screen with its container: tab, pushed inside a tab, sheet or modal. Pushed
   screens live inside their tab, so the tab bar stays. Every sheet and modal has a Close or Cancel.
3. **States.** For each screen with data: loading, empty, no results, error, offline, full. For each
   action: how it is undone, or how it is confirmed when it cannot be.
4. **Type and colour roles.** Two or three sizes of a title face, four or five text styles, and a set
   of colour roles with light and dark values. Every text and colour in the code uses one.

## 2. Draw the look before you write screens

For a new app, a restyle, or a screen unlike the others, follow
[references/visual-direction.md](references/visual-direction.md): find the material, draw a look
sheet, look at it, draw it again. Screen code starts when the look sheet passes its questions.

For a change inside an app that already has a look, take the look from its screens instead.

When the task is only the design, read the first two rows of the table below, and leave the store
table out of the report.

## 3. Read the reference for the job

| The work includes | Read |
|---|---|
| Any screen | [references/screens-and-states.md](references/screens-and-states.md) and [references/look-and-motion.md](references/look-and-motion.md) |
| More than one screen, or both platforms | [references/navigation-and-platforms.md](references/navigation-and-platforms.md) |
| Expo or React Native code | [references/expo.md](references/expo.md) |
| An app that will be published | [references/store-checklist.md](references/store-checklist.md) |

## 4. Check it

- Put the built screens next to the look sheet at the same size. Bring back what was lost on the way.
- Walk the main task from a cold start, then again with every permission refused and no network.
- Go back from every screen. The place, the filters and the typed text are still there.
- Look at every screen on the smallest phone, at the largest text size, in light and dark.
- Open the keyboard on every form.
- Delete the account, then look for what is left: reminders, saved items, drafts, tokens.
- Run the searches at the end of the Expo reference.

A web preview or a type check does not prove native behaviour: hidden titles, content under the
header and fields cut by the keyboard only show on a device. Use a simulator or a phone when the user
allows it, and never one that is already in use.

## 5. Report

Give the path of the look sheet. State what you checked, where you ran it, and what you could not
check. For an app that will be published, include this table with one row for every line of the
store checklist:

| Item | Status |
|---|---|
| Account deletion | Done: Account, Delete account |
| Payments | Not needed: nothing is sold in the app |
| Privacy policy | Needs you: `[PRIVACY POLICY URL]` in Account |
| Data safety form | Needs you: in Play Console |
| VoiceOver | Not tested: needs a phone |

"Not needed" always carries its reason. When a missing fact belongs in the app, "Needs you" points to
a placeholder that is visible there. "Not tested" is never written as done.

## Often missed, even in good work

- Correct and dull: a near-white screen, the system font everywhere, outlined boxes, and the same
  small drawing on every row
- Detail screens placed above the tabs, so the tab bar disappears
- Android's predictive back left off
- A sheet that closes only by swiping or by applying
- No undo anywhere, and an alert instead
- Account deletion that leaves reminders or personal data behind without saying so
- Offline content with no sign of how old it is
- Missing company details mentioned in the report, with no place for them in the app
- A new text size for every case
