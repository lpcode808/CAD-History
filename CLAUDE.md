# CLAUDE.md

`AGENTS.md` is the canonical project instruction file. Read it along with `docs/prd.md` before touching structure or scope. Portfolio-wide conventions live in `~/.claude/CLAUDE.md` and `~/Coding/CLAUDE.md` / `~/Coding/AGENTS.md`.

## What this is

Single-file vanilla JS/SVG "scrollytelling" page (`index.html`), no build step, no framework, no runtime dependencies beyond non-blocking Google Fonts. Deploys to GitHub Pages as-is (`https://lpcode808.github.io/CAD-History/`).

- **Audience:** middle/high schoolers (11–18). No assumed CAD background.
- **Scope (v1):** Bezier curves only, maximum depth. Hermite and NURBS are explicitly cut for now — don't add them back without checking with Justin first.
- **Narrative spine:** all 5 v1 sections in `docs/prd.md` are built (no `.placeholder` divs remain in `index.html`).

## Source material

- `docs/opus-plan.md` — the original strategy discussion (Opus, pre-build). Options considered, open questions, counter-perspectives. Historical context, not a spec — `docs/prd.md` supersedes it on anything the two disagree on.
- `docs/source-deck/text.txt` — full extracted text of the 29-slide MIT deck.
- `docs/source-deck/pages/` — page images (page-01.png … page-29.png) from the same deck.

## Structure

```
index.html                  the whole site
verify.py                   automated WCAG contrast + desktop/mobile Playwright checks
.github/workflows/verify.yml CI running verify.py on push to main and PRs
AGENTS.md                   canonical agent notes, suite boundaries, open calls
README.md                   public repo overview
docs/prd.md                 locked decisions + narrative spine (read first)
docs/roadmap.md             Near/Mid/Long term + Done
docs/overnight-routine.md   protocol for unattended agent runs
docs/opus-plan.md           original strategy discussion (historical)
docs/source-deck/           extracted deck text + page images
docs/archive/               dated screenshots, taken before any UI-meaningful change
.claude/skills/verify/      how to launch + screenshot this app (no build step, Playwright-driven)
```

## Working conventions

- **Vanilla only.** No npm install, no bundler, no d3. If a feature genuinely needs a dependency, that's a decision for Justin, not a default.
- **Mobile-first, WCAG 2.1 AA.** Every interactive control must be keyboard-operable (native `<input type="range">`, proper `tabindex`/`role` on any custom draggable elements) and readable at a phone width. Test both.
- **Shared primitives.** The curve renderer and draggable-point logic should be written once and reused if expanded in v2 — see `docs/opus-plan.md`'s "compounding move" note.
- **Before any UI-meaningful change:** take a dated screenshot into `docs/archive/` (e.g. `docs/archive/2026-07-10-before-bezier.png`) so there's a before/after trail.
- **Verify before calling anything done.** Run `python3 verify.py` and follow `.claude/skills/verify/SKILL.md` to screenshot and visually inspect desktop + mobile views.

## How to add or update an interactive section

1. Check `docs/prd.md`'s narrative spine table and confirm scope changes with Justin.
2. Reuse the curve renderer / draggable-point primitives if the interactive involves a curve or draggable points.
3. Preserve section `id`s and headings so internal links/anchors don't break.
4. Run `python3 verify.py` and verify visually per `.claude/skills/verify/SKILL.md` (desktop + mobile viewport, keyboard-driven interaction).
5. Update `docs/roadmap.md`'s Done column.
