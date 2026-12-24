# Navigation and platforms

## Choose the container

Go down the list and stop at the first match.

| The destination is | Use |
|---|---|
| One of the few places people return to all the time | A tab |
| A detail of something in a list, or a setting inside settings | A pushed screen |
| A short choice or small task where the screen behind still matters | A bottom sheet |
| A task with a start and an end: compose, book, edit | A modal with Cancel and a named action |
| Camera, player, sign-in | A full-screen modal |

## Tabs

- Tabs are places, never actions. "Add" is a button, not a tab.
- Three to five, each with an icon and a one-word label that stays visible. With two places, use no
  tab bar. Choose them from this app, not from the usual Home, Search, Plus, Alerts, Profile.
- The bar stays visible on pushed screens and disappears only under a modal.
- Each tab remembers its screen and scroll position. Tapping the active tab goes back to its root.
- Do not disable or hide a tab that has no content. Open it and explain what will be there.

## Back

- The iOS edge swipe and the Android back gesture work on every screen. Do not cover them with a
  carousel, a map or a custom gesture.
- Back returns to the same scroll position, filters and half-written text.
- Interrupt back only to protect unsaved work, and offer to keep the draft.
- Android has no on-screen "Back" prompt of your own. The app bar arrow and system back are enough.

## Sheets and modals

- One at a time. Close the first before you open the next. A sheet that needs its own back stack is
  a pushed screen.
- Always show a Close or Cancel button. The grabber alone is easy to miss.
- System back closes the sheet, not the screen under it.
- A bottom sheet is not for the main path. A product page is a pushed screen, and a booking or a
  checkout is a full-height modal with Cancel.

## Every way in

A notification, a link or a widget opens the exact item, with a back path to its list. If sign-in
interrupts, the person continues where they were going afterwards.

## Where iOS and Android differ

Share the structure, the content and the brand. Let these follow each system:

| | iOS | Android |
|---|---|---|
| Tap target | 44x44 pt | 48x48 dp |
| Icons | SF Symbols | Material Symbols |
| Screen title | Large title that collapses on scroll | Top app bar |
| Press feedback | Dim or slight scale | Ripple |
| Undo message | Your own banner, the system has none | Snackbar with an action |
| Choices about an action | Action sheet | Dialog or bottom sheet |
| Depth | Materials on bars and controls | Tonal surfaces |
| Colour | Your own roles. System colours only inside system controls | Your own roles. Decide if you follow the wallpaper colours |
| Text unit | Dynamic Type styles | `sp`, Material type roles |
| Screen before a permission | One button that opens the system alert, no way out | Must have a way to cancel |

Date pickers, switches, share sheets and photo pickers are the system ones on both.

## Screen edges

- Backgrounds and photos run under the status bar and the bottom bar. Text and controls do not.
- Use the insets the system reports, never a fixed number such as 50.
- A fixed button at the bottom sits above the home indicator, above three-button navigation and
  above the open keyboard.
- Lay out by available width, not by device name. Check the smallest phone first, then landscape,
  a folded screen or a tablet if the app supports them.

## Reach

People shift their grip and mostly tap the middle of the screen, not only the bottom.

- Main content and choices go in the middle.
- A single main action can be fixed at the bottom, where both systems teach people to look.
- Nothing small or important in the corners. Targets near an edge need to be larger.
- Keep destructive actions away from frequent ones.
