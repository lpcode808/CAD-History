# CAD History Explorable

An interactive single-file explainer on how CAD software represents curves, built for middle and high school learners (ages 11–18) with no assumed CAD background.

Live site: https://lpcode808.github.io/CAD-History/

## What's inside

1. **Why CAD?** — Framing how computers store shapes as numbers.
2. **Pixels vs. shapes** — Side-by-side raster `<canvas>` vs. vector `<svg>` zoom interactive.
3. **A curve is a dial** — Parametric `u` (`0 → 1`) slider and animator tracing a curve point by point.
4. **Bezier curves: control by points** — 3–8 draggable and keyboard-nudgeable control points evaluated with de Casteljau's algorithm, with a pre-drag ghost curve to make global modification visible and high-degree oscillation at 6+ points.
5. **So what?** — Plain-language synthesis connecting Bezier curves to fonts, SVGs, game paths, and pen tools.

## Run locally

Zero build step, zero dependencies. Open `index.html` directly, or serve the folder:

```sh
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Project docs

- `docs/prd.md` — Locked v1 scope (Bezier-only, K–12 register, success criterion).
- `docs/roadmap.md` — Completed sections and near/mid/long-term queue.
- `docs/opus-plan.md` — Original pre-build strategy notes (historical).
- `docs/source-deck/` — Extracted text and slides from MIT 16.810 Lecture 3a (Prof. Olivier de Weck, 2007).
- `docs/archive/` — Dated before/after verification screenshots.
