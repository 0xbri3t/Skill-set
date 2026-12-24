# Screens and states

## First screen

Open on the thing the app is for: the list, the map, today's plan. It is not a cover, a greeting or
a row of statistics. The launch screen looks like the first screen, without a logo or slogan, and
the app opens where the person left it.

## First use

- Start with no onboarding. Slide tutorials do not help people do the task.
- Teach inside the task: a useful empty state, one tip at the moment it helps.
- Let people look around before asking for an account. Ask when something needs one, and say why.
- Ask only for what the next step needs. Give sensible defaults for the rest.

## States

List these for every screen that shows data, before you build it:

| State | What people see |
|---|---|
| Loading | The shape of the content, not a spinner over the whole screen. The tab bar stays usable. |
| Empty, first time | What will be here and the one action that fills it |
| Empty, no results | What they searched, and a button to clear the filters |
| Error | What failed, what still works, and Retry. Content already loaded stays on screen. |
| Offline | Saved content with its age, a quiet notice, and only the actions that need network turned off |
| Refreshing | Old content stays while the new arrives |
| Full | Real lengths: a one-letter name, a very long name, 0, 1 and 1,000 items, no photo |

An action has states too. The button keeps its label, shows progress and cannot fire twice. Show a
result at once when it is easy to undo, such as a favourite. Never show a payment or booking as done
before it is.

## Forms

- Labels stay visible above the field. A placeholder is only an example.
- Set the right keyboard, autofill and capitalisation on each field. Email, phone and one-time codes
  each have their own.
- The return key goes to the next field and submits on the last. Number pads have no return key, so
  leave a visible way forward.
- The keyboard never covers the active field or the main button.
- Offer choices instead of typing: date picker, stepper, a short list.
- Check a field when the person leaves it, not on the first letter. Put the message under the field
  and say how to fix it.
- Submit can stay enabled and jump to the first problem, or stay disabled with the missing item
  named next to it. A grey button with no reason is not an option.
- Typed text survives errors, going back, a phone call and a restart.
- The final button says what happens: "Pay €64", "Send invitation".

## Permissions

Ask when the person uses the feature that needs it, never at launch. Tapping "Scan a receipt" is the
moment to ask for the camera.

1. The request text says what the app does with it, as a benefit: "The camera reads the total from
   your receipts, so you do not type it".
2. When the context already explains it, go straight to the system alert.
3. When it needs a screen first, follow the platform:
   - **iOS:** one button, "Continue", that opens the system alert. No "Not now", no close button, and
     never label it "Allow".
   - **Android:** include a way to cancel. The person can go on without it.
4. If they say no, the app keeps working, shows what is missing in place, and offers a link to
   Settings. It does not ask again on every visit.

Prefer the option that needs no permission: the system photo picker, an approximate location.

## Destructive actions

- Can it be undone? Do it and show "Undo". No alert.
- If not, ask once. Name the thing and the result: "Delete the March report?", with the buttons
  "Delete report" and "Keep report".
- The destructive option is never the highlighted default.
- Deleting an account also clears its reminders, stored files and tokens.

## Settings

Every setting changes something real and is still there after a restart. If a switch does nothing,
remove it.
