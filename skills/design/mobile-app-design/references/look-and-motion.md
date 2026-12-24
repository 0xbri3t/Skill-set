# Look and motion

## What makes an app look generated

Each of these is what comes out when nobody chose. Start from the right column.

| Generated | Start from |
|---|---|
| A tinted rounded square with an icon at the start of every row | A bare icon, or no icon |
| Purple to blue gradient on the header, button and welcome screen | A palette taken from the subject, in the background too |
| The same white rounded card on grey for everything | A tinted screen. Picture panels for things people choose by look, rows for things they compare. |
| Emoji as icons | One icon family, matched to the text weight |
| Five tabs and a centre plus button, whatever the app | Tabs taken from what people do here |
| "Good morning, Alex" above three number tiles | The main object of the app, first and largest |
| Three slides with a drawing, a title and dots | No slides. The first task. |
| An alert for success, for errors and for news | A change on the screen, or a message in place |
| A small capital label above every title | The title alone |
| Blur and glass on cards | Glass only on bars and controls that float over content |
| The same large radius on everything | A small radius scale. Inner radius = outer radius minus padding. |

Identity lives in colour, type, pictures, wording and **one** signature element. How to find them is
in [visual-direction.md](visual-direction.md). Navigation, switches, pickers and back stay familiar.
Put the brand in the content first and customise the bars last, if at all.

## Type

- Text, controls and bars use the system font: legible, complete, and it follows the person's
  settings.
- Screen titles, item names and large figures use a face with character that fits this product. At
  those sizes it is as easy to read as the system font. Check its licence and languages, and let it
  grow with the text setting too.
- Use two or three sizes of the title face, and four or five text styles from the system scale, in the
  whole app.
- All text grows with the system setting. Body is 17 pt on iOS and 16 sp on Android, and nothing
  goes under 11.
- At the largest size, rows stack and wrap. Nothing is cut or overlaps. Limit growth only on bars
  and badges that cannot wrap.
- Same-width digits for prices, times and counters. In codes people read or type, leave out 0, O, 1
  and I, or use a face that tells them apart.
- Between names and facts, hierarchy comes from size and face. Inside text, it comes from weight and
  colour. No thin weights on small text.

## Colour

- Name roles, not colours: background, surface, text, secondary text, separator, accent, danger.
  Each has a light and a dark value.
- Neutrals share one hue. Secondary text on a coloured surface takes its tint, not grey.
- Contrast is 4.5:1 for text, 3:1 for large text, icons and the focus edge, measured in both themes.
  A filled field with its label above it needs no outline.
- Status has a word or an icon as well as a colour: "Payment due", not a red date.
- Dark mode is designed: raised surfaces get lighter and accents lose some saturation.
- Tint shadows with the surface colour. Ease the fade of a gradient behind text over a photo.

## Layout

- One spacing scale on 4. One side margin, 16 or 20, on every screen.
- Two left edges per block: one for pictures or icons, one for text.
- Content starts at the top. Centre it only on empty states and confirmations.
- One main action per screen. Show the few options people use and move the rest to a menu.

## Motion

First ask how often it happens:

| How often | Motion |
|---|---|
| All day: tabs, rows, toggles, typing | The system's own, or none |
| A few times a day: menu, sheet, detail | Short and quiet, under 300 ms |
| Rare: a goal reached, a first time | One special moment |

- Screen transitions come from the system. Do not rebuild them.
- Every control reacts on touch down, in the platform's way. If you scale, go to 0.97.
- Enter with ease-out, or a spring without bounce. Never start from size zero.
- Things grow from what opened them, and leave the same way.
- Bounce only after a flick. A menu opened with a tap does not bounce.
- Icons that change state crossfade with a little scale.
- Lists do not animate in on every visit, or while scrolling.
- With Reduce Motion on, travel becomes a short fade.

## Gestures

- The element follows the finger exactly, resists at the limit, and continues at the speed of
  release.
- It can be caught and reversed at any moment.
- Every gesture also has a button or a menu item. Swipe to delete is a shortcut, not the only way.

## Haptics

Haptics confirm, they do not decorate. Use the system types for what they mean: selection in a
picker or stepper, success or error when a real result arrives, a light impact when something snaps
into place. None on plain taps, navigation or scrolling. Always together with something visible.

## Accessibility

- Each control has a name, a role and a state: "Mute, button, selected", not "icon".
- A row reads as one item, in the order you see it.
- Results that appear without a tap are announced.
- Test with VoiceOver and TalkBack, not only by reading the code.
