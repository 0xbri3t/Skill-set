# Motion

## First: should it move at all?

| The thing is | Then |
|---|---|
| Moved by the keyboard (arrow keys, shortcuts, Escape, command palette) | No animation. A transition reads as lag. `scroll-behavior: smooth` also slows down Tab, so scroll smoothly only on a click. |
| Used all day (rows, lists, toolbars) | Instant state change, no hover transition. The more it is used, the less it animates. |
| The next tooltip after one is already open | No delay, no animation. The user already waited once. |
| Anything else | Animate it if the motion shows where it came from, where it went, or that it worked. |

## Values

| Situation | Do this |
|---|---|
| Button press | `scale: 0.97` on `:active`, on every button: steppers, rows, icons and links that act as buttons |
| Menu, popover or dialog appears | From `scale: 0.95; opacity: 0`. Never from `scale(0)`, which comes from nowhere. |
| Popover or dropdown origin | Grow from the trigger: `transform-origin` at the button. Radix: `var(--radix-popover-content-transform-origin)`, `var(--radix-dropdown-menu-content-transform-origin)`. Base UI: `var(--transform-origin)`. |
| Duration | Under 300ms for UI. 180ms on a select feels better than 400ms. The signature effect and objects that travel across the page may take up to 500ms. |
| Entering or leaving | `ease-out`. Never `ease-in`: same duration, feels slower. |
| Moving across the screen | `ease-in-out`. Never `linear`: things speed up and slow down like a car. |
| Curve | Custom over built-in, for example `cubic-bezier(0.645, 0.045, 0.355, 1)` for ease-in-out |
| A group appears | Stagger about 70ms per item so the eye is led in order. Motion: `delayChildren: stagger(0.07)`. |
| Icon swaps to another icon | Crossfade with scale and `filter: blur(2px)`. Without the blur you see two icons. |
| Element replaces another | The new one takes its place at once. Motion: `<AnimatePresence mode="popLayout">`, with a non-static position on the parent. |
| Card opens into detail | Grow the same element (Motion `layoutId`, or a view transition). Do not swap in a second one. |
| Object travels (add to basket) | Move on an arc. At the peak, scale up to 1.3 and grow the shadow. |
| Number changes | Roll the digits like an odometer, with `tabular-nums` |
| Action succeeds | Draw the check and pulse the control once |
| Scroll or drag passes the edge | Rubber-band with resistance, then spring back. No hard stop. |
| Image or section reveals | Wipe with a mask or `clip-path`, not only a fade |
| Dialog opens | Dim and blur everything behind it. If everything is loud, nothing is. |

## Fixes

- **Hover flickers:** the hovered element moves out from under the pointer. Listen on a parent
  that stays still and move the child: `.box:hover .box-inner`.
- **Hover sticks on phones:** put hover effects inside
  `@media (hover: hover) and (pointer: fine)`.
- **Element jumps by a pixel at the start or end:** the browser is switching between CPU and
  GPU rendering. Add `will-change: transform` to that element only.
- **Choppy:** target 60fps and never drop under 24. Animate `transform`, `opacity`, `filter`
  and `clip-path`, not `width`, `height`, `top` or `left`.
- **Reduced motion:** under `prefers-reduced-motion: reduce`, replace travel with a short fade.

## Example: press, origin-aware menu, instant tooltips

```css
.button { transition: scale 120ms ease-out; }
.button:active { scale: 0.97; }

.menu {
  transform-origin: top right; /* the corner that touches the trigger */
  /* visibility is in the list so the menu stays visible until its exit has finished */
  transition: scale 180ms ease-out, opacity 180ms ease-out, visibility 180ms;
}
.menu[data-closed] { scale: 0.95; opacity: 0; visibility: hidden; }

/* .is-warm goes on the toolbar once a tooltip has shown, and off about 300ms after leaving */
.tooltip { transition: opacity 120ms ease-out 400ms; }
.toolbar.is-warm .tooltip { transition: none; }
```

Libraries already handle the tooltip case: Radix has `skipDelayDuration` and
`data-state="instant-open"`, Base UI has `data-instant`. Turn the transition off on those states.
