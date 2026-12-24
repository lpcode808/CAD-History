# CAD History Explorable — agent notes

Read these before editing:

1. `docs/prd.md` — locked v1 scope, audience, and narrative spine.
2. `docs/roadmap.md` — completed sections and open queue.
3. `CLAUDE.md` — structure and working conventions.
4. `.claude/skills/verify/SKILL.md` — launch/screenshot guide and `flex: none` gotcha.

## Role in the 4-repo CAD suite (keep separate)

- **`CAD-History` (this repo, public):** foundational K–12 (ages 11–18) curve math explorable — pixels vs. vectors, parametric `u` dial, and Bezier control points. Links quietly to `CAD-Intuition-Gym` in the footer.
- **`CAD-Intuition-Gym` (public):** interactive GUI parametric modeling judgment transferring to Onshape.
- **`CAD-in-the-Cloud` (private repo, public Pages):** archival R&D log of 27+ real agentic CAD/3D-printing builds and a scrubbed 20-project showcase.
- **`cad-via-code` (public):** distilled code-first CAD playbook and agent lookup KB (`lessons.json`).

Keep these repos separate; link lightly where learners graduate rather than combining code or content.

## Hard rules

- **Single-file vanilla `index.html`.** No build step, no bundler, no npm runtime dependencies, and no d3.
- **Bezier-only v1 scope.** Do not add Hermite, B-Spline, NURBS, 3D surfaces, or a history timeline without Justin's explicit sign-off (`docs/prd.md`).
- **WCAG 2.1 AA, mobile-first.** Every interactive control must work via keyboard and touch; keep text contrast ≥ 4.5:1 and graphical UI strokes ≥ 3.0:1.
- **Zoomed panel gotcha:** keep `flex: none` on `#rasterCanvas` and `#vectorSvg` inside `overflow: hidden; display: flex` viewports so flex-shrink doesn't collapse them.
- **Visual trail:** capture a dated before-screenshot in `docs/archive/` before any UI-meaningful change.

## Verification & CI

- Local automated check (ephemeral HTTP server + WCAG contrast tokens + desktop `800×900` and mobile `375×800` touch Playwright checks for zoom, dial, pre-drag ghost curve, and oscillation):
  ```sh
  python3 verify.py
  ```
- GitHub Actions: `.github/workflows/verify.yml` runs `python3 verify.py` on pushes to `main` and PRs.
- Legacy GitHub Pages serves `/` from `main` at `https://lpcode808.github.io/CAD-History/` (note: `docs/source-deck/` is publicly reachable under `/docs/`).

## Open calls for Justin

- **License choice** (note third-party MIT 16.810 reference slides in `docs/source-deck/`).
- **Section 4 `#bezierCount` behavior:** keep resetting dragged points to the default zigzag (guarantees the `6+` oscillation demo) vs. preserving dragged positions with an explicit reset control.
- **Validation:** real-device finger touch pass on a phone and a reader comprehension test with an 11–18-year-old against `docs/prd.md`'s success criterion.
