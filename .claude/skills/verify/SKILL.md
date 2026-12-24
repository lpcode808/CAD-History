---
name: verify
description: How to drive and screenshot CAD-History's single-page app (no build step)
---

# Verifying CAD-History

Single `index.html`, no build step, no dependencies. Runtime surface is the browser.

## Launch

```bash
python3 -m http.server 8934
```

Or run the automated Playwright + WCAG contrast check directly from the repo root:

```bash
python3 verify.py
```

## Drive it

Use Playwright (`npx --yes playwright install chromium` once, then a `.mjs` script with
`import { chromium } from 'playwright'`) — headless Chrome screenshots alone won't exercise
JS interaction (sliders, drag). Always drive controls via keyboard (`.press('ArrowRight')`
on a focused `input[type=range]`) to also confirm keyboard accessibility, not just mouse.

Test at both a desktop viewport (800×900) and a mobile one (375×800) — the page is
mobile-first and layout bugs (e.g. flex shrinking oversized canvas/SVG elements to nothing)
won't show up at one size but will at another.

## Known gotcha

`.viewport` panels use `overflow: hidden` + `display: flex` to window into an
oversized/zoomed canvas or SVG. Flex's default `flex-shrink: 1` will silently shrink
oversized replaced elements (canvas/svg) to fit the container instead of letting them
overflow and clip — looks like the element vanished. Fix/pattern already in place:
`flex: none` on `#rasterCanvas`/`#vectorSvg`, plus scaling via `transform: scale()` with a
`transform-origin` anchored near a feature worth showing (not dead center — center-cropping
a filled shape just shows a solid color at any zoom, which proves nothing).

## Screenshot

```js
await page.screenshot({ path: '/path/to/out.png' });
```
Read the PNG back with the Read tool to actually look at it — don't just check it wrote bytes.
