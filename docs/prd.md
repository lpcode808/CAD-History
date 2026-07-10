# PRD — CAD History Explorable

Source: MIT 16.810 "Engineering Design and Rapid Prototyping," Lecture 3a, Prof. Olivier de Weck, Jan 2007. Full deck text at `docs/source-deck/text.txt`, page images at `docs/source-deck/pages/`. Original strategy discussion at `docs/opus-plan.md`.

## Decisions (locked 2026-07-09)

- **Audience: middle/high schoolers** (ages 11–18). K-12 register — scaffolded explanations, no assumed CAD background, simplified math notation. This rules out presenting the deck's summation-with-binomial-coefficients formulas as-is; every equation needs a plain-language gloss before or instead of the notation.
- **Scope: Bezier only, maximum depth.** Cut Hermite and NURBS from v1 entirely (contra Opus-plan's "all four, proportional" lean — deliberately picked the narrower, deeper Bartosz-style option instead). The curve-ladder narrative ("each curve fixes the last one's flaw") is sacrificed for a single interactive done really well. Hermite/NURBS can return in a v2 if the Bezier page earns it.
- **Implementation: single-file vanilla JS/SVG scrollytelling page** (`index.html`). No d3, no build step, no framework — matches the portfolio's "vanilla JS + single-file HTML" default for simple/demo tools and this project's now-small scope (Option 1 from opus-plan.md, chosen over the hub+standalone or hybrid options because the reduced scope no longer risks a 2500+ line file).
- **Dependencies: none.** Draggable points and the curve renderer are hand-rolled (~30–60 lines each per opus-plan's estimate). Google Fonts via `<link>` is the only external request.
- **Voice:** Justin's exploratory/conversational voice, dialed toward a younger reader — plain language over jargon, concrete before abstract, short paragraphs.
- **Visual style:** portfolio default font stack (Sora / Source Serif 4 / JetBrains Mono), mobile-first, WCAG 2.1 AA (keyboard-operable controls, sufficient contrast, `aria-live` regions for dynamic readouts).
- **Bret Victor / LLM disclaimer:** small footer note, not front-matter — this is a built artifact, not a claim of originality on the interaction-design ideas it draws from.
- **Hackathon entanglement: none for v1.** This is a hand-built project. Not an input to or benchmark for the explorable-explanation generator (Opus-plan's Option 4) — that's explicitly out of scope until this is built and validated by hand.

## Success criterion

A learner with no CAD background leaves the page able to explain, in their own words, why moving one point on a Bezier curve changes the *whole* curve — and why that's a genuine limitation, not just a fun fact.

## Non-goals

- Not a CAD tutorial (doesn't teach SolidWorks/AutoCAD usage).
- Not a math class (no derivations, no proofs).
- Not an exhaustive history of CAD (history section is optional polish, see roadmap).
- Not covering Hermite, B-Spline, or NURBS curves in v1.
- Not covering surfaces (deck slide 28 — 3D, explicitly out per opus-plan.md).
- Not a side-by-side comparison mode across curve types (no comparison to make when scope is Bezier-only).

## Narrative spine (v1, Bezier-scoped)

| Section | Hook | What the learner manipulates | The realization |
|---|---|---|---|
| 1. Why CAD? | Punch card vs. modern part, short framing | Just scrolls | Computers replaced drafting tables; the real question is *how* they represent shapes |
| 2. Pixels vs. shapes | Side-by-side zoom | Zoom slider | Pixels break apart under zoom; vectors don't — shape needs to be *math*, not a grid |
| 3. Curves as functions of a dial | Animated dot tracing a path | Play/pause a parameter `u` | A curve is just "plug in a number, get a point" — this is the trick every curve after this uses |
| 4. Bezier — control by points | Curve with 3–5 draggable control points | Drag points; slider for point count/degree | Predictable curve shape from points, BUT: (a) raise the degree and it oscillates, (b) moving any one point reshapes the *entire* curve — not just nearby |
| 5. So what? | Short recap + real-world pointer (fonts, SVG, video game paths all use this) | none | Bezier curves are everywhere once you know to look |

Section 4 is the deep centerpiece — most of the build time and page real estate goes here.

## Tech constraints

- Single `index.html`, GitHub Pages deploy (no build step).
- SVG for the draggable-point interactives (native hit-testing, accessible via `role`/`tabindex` on control points).
- Canvas only where raster degradation needs to be shown (Section 2).
- Must work on a phone in portrait orientation — panels stack, dragging must work via touch events (`pointerdown`/`pointermove`/`pointerup`, not mouse-only).
