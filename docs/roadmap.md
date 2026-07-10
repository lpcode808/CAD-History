# Roadmap

Scope and decisions locked in `docs/prd.md`: audience = middle/high schoolers, v1 scope = Bezier curves only (Hermite and NURBS cut).

## Done

- Repo structure set up: `index.html` shell, `docs/prd.md`, `docs/roadmap.md`, `docs/overnight-routine.md`, `docs/opus-plan.md`, `docs/source-deck/`.
- Section 1 (intro / "Why CAD?") — written, static, no interactive needed.
- Section 2 (Pixels vs. shapes — Vector vs. Raster zoom interactive) — built and verified. Shared star geometry feeds both a canvas raster panel and an SVG vector panel; zoom slider (keyboard-accessible) scales both via `transform: scale()` anchored near a spike-edge (not dead center, so the staircase-vs-smooth-edge contrast stays visible at every zoom level — this was a real bug caught in verification, see git history).
- `.claude/skills/verify/SKILL.md` — captures the launch/screenshot recipe and the flex-shrink gotcha discovered while building Section 2.

## Near term

- **Section 3 — the parametric-curve dial.** A single slider/play control for a parameter `u` from 0 to 1, with a dot tracing a path (start with something simple — a quarter-circle or S-curve, not Bezier yet). Goal: land "a curve is just a dial that outputs a point" before Bezier curves show up, so the control-point interaction in Section 4 doesn't feel arbitrary. This is a genuine prerequisite for Section 4, not just sequencing — Section 4 assumes the learner already has this mental model.

## Mid term

- **Section 4 — the Bezier interactive (the deep centerpiece).** 3–5 draggable control points, degree/point-count control, and a guided reveal of the two drawbacks named in the source deck: oscillation at higher degree, and global modification (moving one point reshapes the *whole* curve, not just nearby). This should get the most build time and page real estate of the entire page — budget accordingly, don't rush it to ship something Section-3-sized.
- **Section 5 — wrap-up / so-what.** Short recap + real-world pointers (fonts, SVG, game paths). Deliberately brief — a landing, not a new lesson. Low effort once Section 4 exists.
- **Copy pass on Section 1.** Once the interactives exist, revisit the intro copy to make sure it's setting up the right expectations for what follows.

## Long term (not scheduled, needs Justin's call before starting)

- **History section (Tier A from `docs/opus-plan.md`).** Only worth building if real archival assets can be found (SKETCHPAD footage, light pen photos, early AutoCAD screenshots) — a bullet-point history section without them is worse than no history section at all, per opus-plan's own counter-perspective. Don't start without sourcing images first.
- **Re-expanding scope to Hermite and/or NURBS.** Deliberately cut for v1 (see `docs/prd.md`). Revisit only if the Bezier section is shipped, tested with an actual reader in the target age range, and earns a sequel.
- **Side-by-side comparison mode across curve types.** No comparison to make while scope is Bezier-only. If scope ever expands to include multiple curve types, this needs an owner UX decision first (how does a learner meaningfully compare four curve types on one screen without it becoming visual noise) — sketch the interaction model for review before building.
- **Hackathon / generator entanglement (`docs/opus-plan.md` Option 4).** Explicitly out of scope until this project is built and validated by hand. Don't use this repo as a generator benchmark input without checking first.
