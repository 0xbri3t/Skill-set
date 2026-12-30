---
name: ui-ux-design
description: Use when designing, building, restyling or reviewing a website, landing page, web app screen, component or animation, when an interface looks generic, vibe-coded or AI-made, when motion feels slow, shaky or cheap, or before publishing a site.
---

# UI and UX design

An interface stops looking generated when each choice is made for this visitor and the small
details hold up in use.

The user's word and their own design rules come first. Where they conflict with this skill, follow
them.

## 1. Decide before you build

1. **Visitor.** Write one sentence: who they are and what they need from this screen.
2. **References.** Look at the project's design system, the user's Figma or past work, and real
   sites in the same field. Take the design language, never the content.
3. **Type budget.** Define three font-size tokens, four at most, before the first component. A
   responsive `clamp()` counts as one. Every `font-size` in the code uses one of these tokens.
4. **One signature.** Choose the one thing people will remember. Everything else stays quiet.
5. **Visuals.** Use the user's photos and videos first. Without them, draw in SVG or offer image
   generation. Ask before you run a 3D render or any other long GPU job on the user's computer.
6. **Before.** When the page already exists, capture it now, before the first edit. The report needs
   it: see [references/before-and-after.md](references/before-and-after.md).

## 2. Read the reference for the job

| The work includes | Read |
|---|---|
| Any interface | [references/visual-polish.md](references/visual-polish.md) and [references/motion.md](references/motion.md) |
| A hero, landing page, portfolio or special effect | [references/hero-and-effects.md](references/hero-and-effects.md) |
| A site that will be public | [references/launch-checklist.md](references/launch-checklist.md) |

Build these in from the start, without waiting to be asked:

| The page is | Build in |
|---|---|
| A landing page, home page or portfolio | An opening, a text reveal, one signature effect, and interface motion |
| A dashboard, web app or form | Interface motion: press, open and close, step changes, loading, success |

## 3. Use it in a real browser

Screenshots are not enough. At 375px and 1280px wide:

- Click every control. Send each form empty, wrong and right.
- Go through the page with only the keyboard.
- Turn on reduced motion, then turn JavaScript off. The content is still there.
- Slow the animations down and look for jumps, flicker and doubled icons.
- Count the computed font sizes. More than four means the type budget was not followed.

Fix what you find, then check again.

## 4. Go back through the references

Open each reference you used and take its rules one at a time, every bullet and table row:

1. Find every place on the page where the rule applies. A press rule applies to every button, not
   only to the main one.
2. Try it there in the browser. Reading the code does not count.
3. Fix it, then move to the next rule.

Whoever built the page overlooks its gaps. If you can start another agent, give it only the page
and the references, have it list every rule that is not followed, and fix what it finds. The numbers
in the report are the ones from this check.

## 5. Report

The report is a page with pictures, made as
[references/before-and-after.md](references/before-and-after.md) says: before on the left, after on
the right, a still for a change you can see at rest and a GIF for anything that moves. The work is
not finished until the user can open it.

State what you checked and what you could not check. Every report includes this table, with one row
for each thing section 2 says to build in:

| Built in | What it does |
|---|---|
| Opening | Expanding hero, 900ms, once per session |
| Text reveal | Left out: the user asked for a still headline |
| Signature effect | Image accordion in "Our breads", opens on tap on a phone |
| Interface motion | Press on buttons, menu grows from its trigger, steps slide |

"Left out" always carries its reason.

It also includes the result of section 4, with one row for each reference:

| Reference | Followed | No place for it | Not followed |
|---|---|---|---|
| Motion | 18 | 6: no tooltips, no dragging | 1: digits do not roll, the total changes all day |

For a public site, the report also includes this table with one row for every line of the launch
checklist:

| Item | Status |
|---|---|
| Terms page | Done |
| Cookie banner | Not needed: the site sets no cookies |
| Company number | Needs you: `[COMPANY NUMBER]` in the footer |

"Not needed" always carries its reason. "Needs you" always points to a placeholder that is visible
on the site.

## Often missed, even in good work

- A landing page with no opening, and nothing about it in the report
- A report in words only, or no picture of the page as it was before
- Ten or more font sizes, because each section set its own
- No terms page, 404 page, `sitemap.xml` or `robots.txt`
- Forms with no consent and no spam protection
- Missing business details mentioned in the report, but with no place for them on the site
- Icons and numbers that jump from one state to the next
