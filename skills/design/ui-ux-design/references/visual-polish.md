# Visual polish and usability

## Start from what exists

Read the project's design system (tokens, theme file, Figma) and use its values. When the system
lacks a value, keep the meaning and change the shade: a success green tuned to this palette, not
the default green.

## Alignment

- **Fewer alignment lines.** Trace every left edge in a block. Two is a good count: one for icons
  or marks, one for text. One stray edge is what looks off.
- **Highlights stick out past the text.** The active or hovered row extends its background
  outward, so its icon and label stay on the same lines as the other rows.
  `margin-inline: -12px; padding-inline: 12px`.
- **Hang quote marks outside the text** so every line starts on one edge. Use a negative
  `text-indent` on the opening mark. `hanging-punctuation: first` only works in Safari.
- **Logo lockup, the 2x rule.** Letter height is X. Icon height is 2X, centred vertically on the
  letters. The gap is X/2. Start there, then adjust by eye.

## Colour

- **One hue for all neutrals.** Text, borders, dividers and surfaces share the hue of the
  background. Blue-grey text on a warm background is a common AI tell.
- **Tint shadows on coloured backgrounds.** Use a darker shade of the background. Grey looks dirty.
- **Ease gradients.** A two-stop fade leaves a visible line. Use several stops:

```css
.scrim {
  background: linear-gradient(to bottom,
    rgb(0 0 0 / 0.72) 0%, rgb(0 0 0 / 0.53) 19%, rgb(0 0 0 / 0.28) 47%,
    rgb(0 0 0 / 0.14) 65%, rgb(0 0 0 / 0.05) 81%, rgb(0 0 0 / 0) 100%);
}
```

- **Fade overlapping items as one group.** Set `opacity` on the parent. On each item, the overlaps
  show through.
- **Contrast.** 4.5:1 for text, 3:1 for large text and control edges. Measure it, including text
  over images.
- **Urgency in words.** "Past due" with an icon and a stronger button, not a date in red. Not
  everyone can see red.

## Type

- **Three font sizes on the whole site, four at most.** Create hierarchy with weight, colour
  and space before you add a size.
- **Choose the typeface on purpose.** Do not ship the one that came by default.
- **No thin weights on small text.** Under about 18px, use 400 or more.
- **Slashed zeros in codes** (access codes, IDs, references): `font-variant-numeric: slashed-zero`.
  Check that the font has them.
- **Button text stays on one line.** `white-space: nowrap`, and shorten the label until it fits on
  a small phone.

## Small screens

- **Nothing scrolls sideways** at 320px and 375px. Usual causes: long URLs
  (`overflow-wrap: anywhere`) and flex or grid children without `min-width: 0`. Fix the cause
  instead of hiding overflow on `body`.
- **Full-height sections use `100svh`.** With `dvh` the content jumps when the address bar hides.
- **Tap targets are 44px or more.** Around a smaller icon, extend the hit area:

```css
.icon-button { position: relative; }
.icon-button::before {
  content: ""; position: absolute; top: 50%; left: 50%;
  width: max(100%, 44px); height: max(100%, 44px); translate: -50% -50%;
}
```

Keep neighbours far enough apart that these areas do not overlap. A checkbox or radio counts
together with its label: make the whole row clickable and at least 44px tall.

## Decisions and response

- **Big and close beats tiny and far (Fitts).** Give a dialog a full-width button near the pointer
  or thumb, not only a small close icon in the corner.
- **Fewer choices, faster decisions (Hick).** Show the three actions people use and move the rest
  behind "More".
- **One button stands out** per view.
- **Respond in under 400ms (Doherty).** Update the interface at once, send the request behind it,
  and roll back with a message if it fails. A like should not wait for a spinner.
- **Buttons say what happens.** "Book workshop", not "Submit".
- **Never remove the focus ring.** Restyle it with `:focus-visible` so it is visible on every
  background. Complete every form using only the keyboard.
