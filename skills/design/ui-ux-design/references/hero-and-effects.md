# Heroes and signature effects

## Unslop a hero, in this order

1. **Remove the eyebrow**, the small label above the headline.
2. **Cut the clutter.** Delete any text that does not tell people what the product is: taglines in
   the header, captions on the image, "no credit card required" notes.
3. **Change the typeface.** Not the one the model picked first, and no single accent word in italic.
4. **Fix the sizes.** The headline fits on two lines: 66px often works better than 93px. Body text
   is larger than 15px.
5. **Put the image or video full screen** if it is good. No framed box on the right.
6. **Spread the layout.** Title, text and button go to different parts of the screen instead of one
   stack. For example: title bottom left, text right of centre, button bottom right. Keep them on
   shared margins so they look placed. Try several layouts and compare.
7. **Keep the header simple:** logo and links.
8. **Add an opening**, so the page does not pop in. Pick one from the table below and keep to its
   limits.
9. **Reveal the text** with a mask and a good ease-out as the opening ends.
10. **Optional: a media switch**, small thumbnails that change the full background.
11. **Compose the phone version** as its own layout. It must look as good, not only fit.

## Openings that do not look generated

| Opening | What happens |
|---|---|
| Expanding hero | Short logo animation, then a small frame grows into the full hero |
| Shrinking hero | Full-bleed hero shrinks into a rounded panel as you start to scroll |
| Minimal reveal | Quick logo animation, a small swipe, the hero fades in |
| Bold typography | Logo fills up, the loading screen slides away, giant type arrives |
| Abstract video | Simple layout, with video playing inside an abstract shape |
| Logo reveal | Letters slide into place, then the logo moves up and uncovers the page |
| Circular reveal | A circle opens onto the hero, with a subtle text animation |

### Limits for openings and reveals

- The content is in the HTML and readable with JavaScript off. Use CSS keyframes that end in the
  natural state, never a class that JavaScript must add before the text shows.
- The intro takes about one second or less, plays once per session, and never waits on a fake
  percentage.
- Under `prefers-reduced-motion`, skip it.

```css
/* `to` is explicit because clip-path cannot interpolate to `none`.
   Its negative insets keep ascenders and descenders from being cut. */
@keyframes reveal {
  from { clip-path: inset(0 0 100% 0); translate: 0 0.4em; }
  to { clip-path: inset(-20% 0); translate: 0 0; }
}
.hero-title { animation: reveal 700ms cubic-bezier(0.22, 1, 0.36, 1) backwards; }
@media (prefers-reduced-motion: reduce) { .hero-title { animation: none; } }
```

A one-off hero reveal may run past the 300ms limit that applies to interface motion.

## Choosing an effect

Start from the person on the other side of the screen, then fill in this sentence:

> In this section the visitor needs ___. The effect helps them ___. On a phone, ___ is still easy.

If you cannot fill it in, or the effect gets in the way of buying or booking, choose another one
from the table. A landing page, home page or portfolio has one signature effect.

The strongest effects use **direct manipulation**: the page moves when the visitor moves.

| Effect (name to use in prompts) | Use it to |
|---|---|
| Multi-layer parallax scrolling | Help people imagine being in a place: travel, hotels, architecture |
| Walkthrough zoom | Fly through the window into a house, each button leading to the next room: property, stays |
| Interactive water ripple | Convey calm or freshness: spas, hotels, wellness |
| Kinetic typography | Land the main benefit of a launch |
| Interactive 3D scene | Let people inspect a product whose shape decides the purchase |
| Animated exploded view | Show how a product is built when its engineering is part of the value |
| Scrollytelling | Explain a complex product step by step |
| Dot matrix reveal | Open on a grid of dots that sharpens into the product |
| Expanding image accordion | Compare styles in a small collection, with detail on hover or tap |
| Record wall or book flip | Browse a collection as objects: hover lifts one off the shelf, click opens it into a page |
| Curved 3D carousel | Prove creative skill when the site sells design or development |
| Gamified 3D navigation | Let people explore a brand by playing: entertainment, creative portfolios |
| Particle morphing | Show how many people, devices or data points form one system, or turn one project into the next |
| Liquid distortion | Let the cursor drag a photo like liquid, then settle it back |
| Rift transition | Collapse a section into cracks of pixels that tear open into the next |
| Floral scramble | Place objects in front of and behind the headline that scatter from the cursor |
| Grid collage | Cut a portrait into tiles that keep flipping to other images |
| Warped grid | Bend a wireframe grid around the cursor. A static grid background is slop. |

Every effect needs a touch equivalent, a still version for reduced motion, and a frame rate that
holds on a mid-range phone.
