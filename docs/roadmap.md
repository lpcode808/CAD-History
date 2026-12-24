# Roadmap

Scope and decisions locked in `docs/prd.md`: audience = middle/high schoolers, v1 scope = Bezier curves only (Hermite and NURBS cut).

## Done

- Repo structure set up: `index.html` shell, `docs/prd.md`, `docs/roadmap.md`, `docs/overnight-routine.md`, `docs/opus-plan.md`, `docs/source-deck/`.
- Section 1 (intro / "Why CAD?") — written, static, no interactive needed.
- Section 2 (Pixels vs. shapes — Vector vs. Raster zoom interactive) — built and verified. Shared star geometry feeds both a canvas raster panel and an SVG vector panel; zoom slider (keyboard-accessible) scales both via `transform: scale()` anchored near a spike-edge (not dead center, so the staircase-vs-smooth-edge contrast stays visible at every zoom level — this was a real bug caught in verification, see git history).
- `.claude/skills/verify/SKILL.md` — captures the launch/screenshot recipe and the flex-shrink gotcha discovered while building Section 2.
- Section 3 (A curve is just a dial that outputs a point — parametric-curve dial interactive) — built and verified. Slider + play/pause control for parameter `u` (0–1) drives a dot along a static S-curve (smoothstep easing) drawn in SVG; the same `evaluate(u) -> {x, y}` function both samples the static path and positions the live dot, so they can't disagree. Live `aria-live` readout of u and the (x, y) point, throttled to ~150ms during animation so it doesn't spam screen readers. Verified keyboard-driven (arrow keys on the slider, Enter on the play button) at desktop (800×900) and mobile (375×800) viewports — SVG stays correctly sized at both (flex-shrink gotcha checked and avoided via `flex: none`).
- Section 4 (Bezier curves: control by points — the deep centerpiece) — built and verified. 3–8 draggable control points (default 4, degree shown alongside count) forming a Bezier curve via de Casteljau's algorithm; control points are real SVG elements draggable via pointer events (mouse + touch, `setPointerCapture`) and independently keyboard-operable (Tab to select, arrow keys to nudge, Shift for bigger steps, live `aria-label` position updates). Guided reveal of both source-deck drawbacks, each tied to a real trigger rather than shown at load: global modification (fires on the first committed drag or keyboard nudge) and oscillation at higher degree (fires once the point-count slider reaches 6+, where the same zigzag layout visibly stops tracking the points). Verified with simulated pointer drags and keyboard nudges at desktop (800×900) and mobile (375×800, `hasTouch: true`) viewports; SVG stays correctly sized at both (flex-shrink gotcha checked at the post-drag/high-point-count state, not just default).
- Section 5 (wrap-up / so-what) — built and verified. Static prose landing, no interactive per the PRD: recaps the mechanism behind the success criterion (every value of `u` blends *all* the control points, so no edit is ever local) and points at fonts, SVG, game paths, and the Illustrator/Figma pen tool. This was the last `.placeholder` — the full v1 narrative spine is now built end-to-end.
- Copy, accessibility, and ghost-curve pass (2026-12-24) — replaced the 1957/exactness hero overstatement with accurate 1960s drafting framing; added a dashed pre-drag ghost curve (`#bezierGhost`) in Section 4 so global modification is visually obvious on drag or keyboard nudge; widened handle hit targets (`r="22"`); raised `#dialPlayBtn` text contrast (5.55:1) and SVG curve/polygon strokes (4.08:1) to pass WCAG 2.1 AA; added `<main>`, ARIA labels, `prefers-reduced-motion`, inline SVG favicon, OpenGraph tags, non-blocking Google Fonts, and root `README.md`.

## Near term

- **Section 4 polish: decide whether point positions should survive a point-count change.** Currently moving the count slider regenerates the default zigzag layout, discarding any dragged positions. That reset is what makes the oscillation demo reliable, but it may feel like losing your work — needs a product judgment (keep as-is, preserve-and-extend, or an explicit "reset" affordance). Small scope either way; don't let it grow.
- **Real-device touch pass.** Dragging was verified via Playwright's simulated pointer events with `hasTouch: true`, but nobody has dragged a control point with an actual finger on an actual phone yet. Worth 10 minutes on a real device before calling v1 shippable — check drag feel, hit-target size, and that the page doesn't scroll under a drag.

## Mid term

- **Reader test against the success criterion.** `docs/prd.md`'s success criterion is testable: have someone in the 11–18 range use the page and then explain, in their own words, why moving one point changes the whole curve. What they can't explain is the revision list. (This also gates any Long-term scope expansion, per below.)

## Long term (not scheduled, needs Justin's call before starting)

- **History section (Tier A from `docs/opus-plan.md`).** Only worth building if real archival assets can be found (SKETCHPAD footage, light pen photos, early AutoCAD screenshots) — a bullet-point history section without them is worse than no history section at all, per opus-plan's own counter-perspective. Don't start without sourcing images first.
- **Re-expanding scope to Hermite and/or NURBS.** Deliberately cut for v1 (see `docs/prd.md`). Revisit only if the Bezier section is shipped, tested with an actual reader in the target age range, and earns a sequel.
- **Side-by-side comparison mode across curve types.** No comparison to make while scope is Bezier-only. If scope ever expands to include multiple curve types, this needs an owner UX decision first (how does a learner meaningfully compare four curve types on one screen without it becoming visual noise) — sketch the interaction model for review before building.
- **Hackathon / generator entanglement (`docs/opus-plan.md` Option 4).** Explicitly out of scope until this project is built and validated by hand. Don't use this repo as a generator benchmark input without checking first.
