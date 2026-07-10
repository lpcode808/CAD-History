# Roadmap

Scope and decisions locked in `docs/prd.md`: audience = middle/high schoolers, v1 scope = Bezier curves only (Hermite and NURBS cut).

## Done

- Repo structure set up: `index.html` shell, `docs/prd.md`, `docs/roadmap.md`, `docs/overnight-routine.md`, `docs/opus-plan.md`, `docs/source-deck/`.
- Section 1 (intro / "Why CAD?") — written, static, no interactive needed.
- Section 2 (Pixels vs. shapes — Vector vs. Raster zoom interactive) — built and verified. Shared star geometry feeds both a canvas raster panel and an SVG vector panel; zoom slider (keyboard-accessible) scales both via `transform: scale()` anchored near a spike-edge (not dead center, so the staircase-vs-smooth-edge contrast stays visible at every zoom level — this was a real bug caught in verification, see git history).
- `.claude/skills/verify/SKILL.md` — captures the launch/screenshot recipe and the flex-shrink gotcha discovered while building Section 2.
- Section 3 (A curve is just a dial that outputs a point — parametric-curve dial interactive) — built and verified. Slider + play/pause control for parameter `u` (0–1) drives a dot along a static S-curve (smoothstep easing) drawn in SVG; the same `evaluate(u) -> {x, y}` function both samples the static path and positions the live dot, so they can't disagree. Live `aria-live` readout of u and the (x, y) point, throttled to ~150ms during animation so it doesn't spam screen readers. Verified keyboard-driven (arrow keys on the slider, Enter on the play button) at desktop (800×900) and mobile (375×800) viewports — SVG stays correctly sized at both (flex-shrink gotcha checked and avoided via `flex: none`).
- Section 4 (Bezier curves: control by points — the deep centerpiece) — built and verified. 3–8 draggable control points (default 4, degree shown alongside count) forming a Bezier curve via de Casteljau's algorithm; control points are real SVG elements draggable via pointer events (mouse + touch, `setPointerCapture`) and independently keyboard-operable (Tab to select, arrow keys to nudge, Shift for bigger steps, live `aria-label` position updates). Guided reveal of both source-deck drawbacks, each tied to a real trigger rather than shown at load: global modification (fires on the first committed drag or keyboard nudge) and oscillation at higher degree (fires once the point-count slider reaches 6+, where the same zigzag layout visibly stops tracking the points). Verified with simulated pointer drags and keyboard nudges at desktop (800×900) and mobile (375×800, `hasTouch: true`) viewports; SVG stays correctly sized at both (flex-shrink gotcha checked at the post-drag/high-point-count state, not just default).

## Near term

_(none currently)_

## Mid term

- **Section 5 — wrap-up / so-what.** Short recap + real-world pointers (fonts, SVG, game paths). Deliberately brief — a landing, not a new lesson. Low effort once Section 4 exists.
- **Copy pass on Section 1.** Once the interactives exist, revisit the intro copy to make sure it's setting up the right expectations for what follows.

## Long term (not scheduled, needs Justin's call before starting)

- **History section (Tier A from `docs/opus-plan.md`).** Only worth building if real archival assets can be found (SKETCHPAD footage, light pen photos, early AutoCAD screenshots) — a bullet-point history section without them is worse than no history section at all, per opus-plan's own counter-perspective. Don't start without sourcing images first.
- **Re-expanding scope to Hermite and/or NURBS.** Deliberately cut for v1 (see `docs/prd.md`). Revisit only if the Bezier section is shipped, tested with an actual reader in the target age range, and earns a sequel.
- **Side-by-side comparison mode across curve types.** No comparison to make while scope is Bezier-only. If scope ever expands to include multiple curve types, this needs an owner UX decision first (how does a learner meaningfully compare four curve types on one screen without it becoming visual noise) — sketch the interaction model for review before building.
- **Hackathon / generator entanglement (`docs/opus-plan.md` Option 4).** Explicitly out of scope until this project is built and validated by hand. Don't use this repo as a generator benchmark input without checking first.
