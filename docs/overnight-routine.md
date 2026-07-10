# Overnight Routine

Protocol for an unattended agent run on this repo. You are the orchestrating seat: plan and verify yourself, delegate execution to isolated-worktree subagents (or the `codex` subagent for mechanical/bulk work). Never build inline in the main session — the point of the worktree isolation is that a bad run doesn't corrupt the working tree you're judging from.

## Before starting

1. Read `CLAUDE.md`, then `docs/prd.md` (locked decisions — don't re-litigate audience/scope), then `docs/roadmap.md` (Near/Mid/Long term + Done).
2. Confirm current state matches Done in the roadmap — `git log --oneline -10` and a quick look at `index.html`'s existing sections. If it's drifted, update the roadmap's Done list before planning new work; don't build on a stale picture.

## Per unit of work

1. Pick the next Near-term item. Don't jump to Mid-term until Near-term is done and merged — the roadmap ordering encodes a real dependency (Section 3's parametric-dial mental model is a prerequisite for Section 4's Bezier interactive, not just a sequencing preference).
2. Before any change that alters the UI meaningfully, take a dated screenshot into `docs/archive/` (e.g. `docs/archive/2026-07-10-before-section3.png`) via the recipe in `.claude/skills/verify/SKILL.md`.
3. Delegate the actual build to an isolated-worktree subagent with a self-contained prompt: what section, what it should teach (pull straight from `docs/prd.md`'s narrative spine table), which existing primitives to reuse (curve renderer / draggable-point logic from Section 2 and 4 if they exist by then), and the `.placeholder` div it replaces in `index.html`.
4. When the subagent reports back, **you** verify — don't trust the subagent's self-report. Use `.claude/skills/verify/SKILL.md`: launch the local server, drive the actual controls with Playwright (keyboard-driven, not just mouse), screenshot at both desktop and mobile viewports, and read the screenshots back yourself. Judge output by looking at the diff and the screenshots, not by the subagent's summary.
5. Watch specifically for the flex-shrink gotcha documented in the verify skill — it silently makes oversized canvas/SVG elements vanish and is easy to miss in a static screenshot at 1× zoom. Test at a mid-to-high zoom/interaction state, not just the default state.
6. Open one PR per independently-reviewable unit (one PR per roadmap item, not one giant overnight PR). Status in the PR description: what was built, what was verified, what screenshots prove it, any open questions.

## Guardrails

- Don't touch Hermite/NURBS scope, don't start the side-by-side comparison mode, don't touch the History section — all three are explicitly gated on Justin's call in `docs/roadmap.md`'s Long term section. At most sketch an interaction model in a PR description for review; don't build.
- Stay vanilla — no new npm/CDN dependencies without flagging it clearly in the PR description as a decision that needs sign-off.
- If a roadmap item turns out to need a product decision you can't make from `docs/prd.md` (e.g., exact interaction shape for a slider, which isn't specified), make the smallest reasonable call, note it in the PR description, and move on — don't block the whole run waiting for an answer nobody's there to give overnight.

## After the run

Update `docs/roadmap.md`'s Done section to reflect what actually shipped (not what was attempted). Leave failed/incomplete attempts out of Done — note them as a fresh Near-term item with what went wrong instead.
