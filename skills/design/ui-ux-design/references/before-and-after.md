# Before and after

The user should see what changed without running the project.

## Capture the before first

When the page already exists, capture it before the first edit. If the edits have started, run the
last commit from a separate copy of the project, next to the new version. A new page has no before:
show only the result, and say so.

Capture at 375px and 1280px wide. Block analytics and mock every form request, so a recording never
sends a visit or a lead.

## Still or GIF

| The change is | Show it as |
|---|---|
| Layout, type, colour, spacing, copy | A still, cropped to what changed |
| An opening, transition, press, menu, dialog, scroll or loading | A GIF of 2 to 8 seconds |

One picture for each change that matters, 4 to 8 in total. Leave out the ones where nobody could
tell the two sides apart.

## Same clicks, same moment

Write one script and run it on both versions, so the only difference is the design. Playwright can
record it:

```js
const context = await browser.newContext({
  viewport: { width: 1280, height: 800 },
  recordVideo: { dir: out, size: { width: 1280, height: 800 } },
});
await context.route('**/*', (route) => {
  const request = route.request();
  const { protocol, hostname } = new URL(request.url());
  if (protocol.startsWith('http') && hostname !== 'localhost') return route.abort();
  return request.method() === 'GET' ? route.continue() : route.fulfill({ json: {} });
});
const page = await context.newPage();
await page.goto(url, { waitUntil: 'networkidle' });
await page.waitForTimeout(1000);
await page.click('#menu');
await page.waitForTimeout(1500);
await context.close(); // writes the video
```

Leave a second between clicks. Draw a cursor on the page, because a recording does not show one. To
record an opening, load the page once first and record the second load with session storage cleared.

Then place both side by side, before on the left. `-ss` and `-t` choose the seconds to keep:

```sh
ffmpeg -ss 1 -t 5 -i before.webm -ss 1 -t 5 -i after.webm -filter_complex \
  "[0]scale=640:-2,pad=iw+16:ih:0:0:white[l];[1]scale=640:-2[r];[l][r]hstack,fps=15,split[a][b];\
[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=none" menu.gif
```

Keep each GIF under 5 MB: fewer seconds first, then a smaller width. Without a recorder or `ffmpeg`,
use stills of the start, the middle and the end, and say that the motion is not shown.

Open every file before you send it. Look for blank frames, a banner over the change, and two sides
that are not at the same moment.

## The report page

One HTML file that can be sent to anyone: every picture is inside it as a `data:` URI, and it loads
nothing from the network. Write it in English unless the user asks for another language. Keep it
under 10 MB, and outside the project unless the user wants it there. In order:

1. A small table with the numbers that changed, such as font sizes from 16 to 4.
2. Each picture with a title and one sentence that says what is different, labelled "Before" and
   "After".
3. What got worse or stayed the same, if anything did.
4. The tables from the report in `SKILL.md`.

People who did not see the work will read it, so leave out local paths, private data and unexplained
terms. Then give the user the path to the file, and show it in the conversation when the tool allows
it.
