# CLAUDE.md

CAD History Explorable — an interactive explainer on how CAD software represents curves, built from an MIT 16.810 lecture deck. Portfolio-wide conventions: `~/.claude/CLAUDE.md` and `~/Coding/CLAUDE.md` / `~/Coding/AGENTS.md` (read those too — this file only covers what's specific to this project).

## What this is

Single-file vanilla JS/SVG "scrollytelling" page (`index.html`), no build step, no framework, no dependencies beyond Google Fonts. Deploys to GitHub Pages as-is. Read `docs/prd.md` before touching structure or scope — it locks the decisions (audience, scope, tech choices) so you don't have to re-derive them.

- **Audience:** middle/high schoolers (11–18). No assumed CAD background.
- **Scope (v1):** Bezier curves only, maximum depth. Hermite and NURBS are explicitly cut for now — don't add them back without checking with Justin first.
- **Narrative spine:** `docs/prd.md` has the full section-by-section table. `index.html` has `.placeholder` divs marking exactly which sections are unbuilt and what belongs in them.

## Source material

- `docs/opus-plan.md` — the original strategy discussion (Opus, pre-build). Options considered, open questions, counter-perspectives. Historical context, not a spec — `docs/prd.md` supersedes it on anything the two disagree on.
- `docs/source-deck/text.txt` — full extracted text of the 29-slide MIT deck.
- `docs/source-deck/pages/` — page images (page-01.png … page-29.png) from the same deck.

## Structure

```
index.html              the whole site
docs/prd.md              locked decisions + narrative spine (read first)
docs/roadmap.md           Near/Mid/Long term + Done
docs/overnight-routine.md protocol for unattended agent runs
docs/opus-plan.md         original strategy discussion (historical)
docs/source-deck/         extracted deck text + page images
docs/archive/             dated screenshots, taken before any UI-meaningful change
.claude/skills/verify/    how to launch + screenshot this app (no build step, Playwright-driven)
```

## Working conventions

- **Vanilla only.** No npm install, no bundler, no d3. If a feature genuinely needs a dependency, that's a decision for Justin, not a default.
- **Mobile-first, WCAG 2.1 AA.** Every interactive control must be keyboard-operable (native `<input type="range">`, proper `tabindex`/`role` on any custom draggable elements) and readable at a phone width. Test both.
- **Shared primitives.** The curve renderer and draggable-point logic should be written once and reused — see `docs/opus-plan.md`'s "compounding move" note. Don't duplicate curve-math per interactive.
- **Before any UI-meaningful change:** take a dated screenshot into `docs/archive/` (e.g. `docs/archive/2026-07-10-before-bezier.png`) so there's a before/after trail.
- **Verify before calling anything done.** Use `.claude/skills/verify/SKILL.md` — screenshot and actually look, don't just confirm the file wrote.

## How to add a new interactive section

1. Check `docs/prd.md`'s narrative spine table for what the section should teach and what the learner manipulates.
2. Reuse the curve renderer / draggable-point primitives if the interactive involves a curve or draggable points.
3. Replace the matching `.placeholder` div in `index.html` — keep the section's `id` and heading so internal links/anchors don't break.
4. Verify per the skill above (desktop + mobile viewport, keyboard-driven interaction, not just a static screenshot).
5. Update `docs/roadmap.md`'s Done column.
