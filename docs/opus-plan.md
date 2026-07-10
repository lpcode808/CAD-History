Let me ground this plan in your actual frameworks before drafting — I want to make sure I'm building on your principles, not on my generic intuitions about explorables.Good — I'm grounded in your ADEPT/Bret Victor frame and the vanilla constraint. Here's a strategy + PRD-flavored plan. No code, no artifacts; just thinking and decisions to make.

## What I actually see in this deck

The deck has two halves doing very different jobs. The first half (slides 1-13) is **survey-mode**: what CAD is, who built it, what programs exist. The second half (slides 14-28) is **mechanism-mode**: a four-step ladder where each curve type — Hermite → Bezier → B-Spline → NURBS — was invented to fix a specific complaint about the previous one.

That second half is the gem. The deck buries it in passive bullets ("Two Drawbacks of Bezier curve" → "B-spline curve!" with a tiny arrow), but the structure is actually a **constraint-story**: each new curve loosens a constraint the previous one couldn't. That maps cleanly to your "intentional constraints as a design principle" frame — except here the principle is showing students how innovation often *is* the iterative loosening of a constraint someone earlier accepted.

If I had to summarize the pedagogical opportunity in one line: **the curve family is secretly a narrative, and the narrative is invisible in the deck.** Making it visible is the entire reason to do this.

## Concept map: what earns an interactive, what doesn't

I'd sort the deck's content into four tiers by interactive-ROI:

**Tier A — Pure context (light interactive payoff).** History timeline, list of CAD products, "what is CAD." Useful as scene-setting; doesn't reward direct manipulation. A scrollable timeline with archival images is plenty.

**Tier B — Foundational concept, easy interactive (quick win).** Vector vs. Raster. Drag a zoom slider on a side-by-side and the raster crumbles into pixels while the vector stays crisp. ~1 hour of work, instant aha.

**Tier C — Foundational concept, conceptual interactive (medium quick win).** Parametric vs. nonparametric circle. Animate `θ` from `0 → 2π`, show the dot tracing the circle. Then show what happens when you try to draw a vertical line with `y = f(x)`. The "infinite slope" payoff is subtle but lands.

**Tier D — The main event (the curve ladder).** Hermite → Bezier → B-Spline → NURBS, each as a draggable interactive that reveals one specific limitation the next form solves. This is where Bret Victor lives.

The sequencing dependency that matters: **Tier C unlocks all of Tier D.** Once a learner gets that a curve is a function of `u` returning `[x,y]`, every interactive that follows is just "different ways of computing that function."

## A narrative spine worth defending

Here's the storyline I'd hang the site on, with each section doing one job:

| Section | Hook | What the learner manipulates | The realization |
|---|---|---|---|
| 1. Why CAD? | A 1957 punch-card vs. a modern part | Just scrolls | Computers replaced drafting tables; the question is *how* they represent shapes |
| 2. Pixels vs. shapes | Side-by-side zoom | Zoom slider | Pixels die under zoom; vectors don't — so CAD needs a *math* for shape, not a grid |
| 3. Curves as functions of time | Animated dot on circle | Play/pause `θ` | A curve is just `(x(u), y(u))`; this trick handles vertical lines, dimensions, etc. |
| 4. **Hermite** — control by tangents | Curve with two endpoints + two arrows | Drag the tangent vectors (the deck's exact example!) | The numbers in the matrix are abstract; predicting the shape is hard |
| 5. **Bezier** — control by points | Curve with 3-5 control points | Drag points; slider for degree | Easier to predict, BUT raise the degree and oscillation appears, AND moving any point changes the whole curve |
| 6. **B-Spline** — control point + locality | Curve with many points + order slider | Drag points (notice: only nearby curve changes); change order independently | Local control! Order independent of point count! |
| 7. **NURBS** — weighted control | B-Spline + a weight slider per point | Crank a weight up; watch curve pull toward that point | Can now exactly draw a circle (B-Spline only approximates). Used everywhere. |
| 8. So what? | Static recap | Optional: side-by-side rendering of all four curves on the same control points | Each form is a special case of the next |

The closing realization — "Bezier is a special case of B-Spline, which is a special case of NURBS" — is on slide 26 of the deck, almost as a footnote. It deserves to be the punchline.

## Implementation options (pros, honest cons)

**Option 1 — Single-page scrollytelling.** One `index.html`, sections stack vertically, each interactive is a self-contained `<section>` with its own SVG/canvas. Sticky-position the visual on the right (or top on mobile), text scrolls past it on the left.

- *Pros:* Linear narrative matches the curve-ladder story; one file fits your vanilla constraint; no router, no build, GitHub Pages deploys it as-is; mobile fallback is "stack everything vertically" and it just works.
- *Cons:* The single file gets long (probably 1500–3000 lines by the end). Harder to iterate on one piece without scrolling past the others. If a single canvas has a bug, debugging in a giant file is annoying.

**Option 2 — Hub + standalone explorables.** Landing page with cards. Each card → a focused mini-page (`/hermite.html`, `/bezier.html`, etc.). Each is a separate file you can ship on its own.

- *Pros:* Each page is small and testable. You can publish "just the Bezier one" as a standalone explorable on day 3 and have something real. Matches your past pattern of small standalone HTML demos. Easier to hand off individual pages to a coding agent for iteration.
- *Cons:* Loses the narrative continuity that makes the curve ladder *work*. A learner who only does Bezier never sees the "and then B-Spline fixed this" moment. You'd want strong "next" links.

**Option 3 — Hybrid: long-form site + standalone exports.** Build option 1 (the scrollytelling page), but write each interactive as a self-contained component (one `<script>` block, one container div). Maintain a small build step (or just copy-paste) that emits each interactive as its own `/standalone/bezier.html` for sharing/embedding.

- *Pros:* You get the narrative AND the standalone artifacts. Each interactive becomes its own teachable atom you can demo at conferences. Composable.
- *Cons:* Slightly more discipline. "Components" in a single file is a convention you have to enforce by hand without a framework. Risk of duplicated drawing primitives across exports unless you factor them out.

**Option 4 — Generative / your hackathon project as the engine.** Pipe this deck into your explorable explanation generator. The generator produces a draft, the self-critique loop sharpens it.

- *Pros:* Eats your own dog food. Real test of whether the generator handles a structured-but-narrative-heavy source. Whatever it produces becomes a demo asset for your hackathon submission.
- *Cons:* Premature if Phase 0 isn't running yet. Risk of conflating "is the generator good" with "is the CAD lesson good." Two debugging surfaces at once. Probably best as a *follow-up* once you've built option 1 or 3 by hand.

**My honest lean:** Option 3 if you want a portfolio piece with reuse value. Option 1 if you want the fastest path to "shareable thing." I'd push back on Option 4 as the *first* attempt — too many novel surfaces fighting each other.

## Sequencing — quick wins early, foundations underneath

Here's how I'd order the build to get a publishable thing in ~3 sittings while not painting yourself into a corner:

```
Sitting 1 — foundation + first quick win
  ├── Set up repo, GitHub Pages, basic page shell
  ├── Build the curve renderer primitive:
  │     drawCurve(ctx, fn, u_start, u_end, samples)
  │     This single function powers Hermite, Bezier, B-Spline, NURBS.
  ├── Build the draggable point primitive (SVG-based, ~30 lines)
  └── Ship: Vector vs. Raster zoom interactive (Tier B)
        ↑ This is your "anything works" milestone — share with Eva.

Sitting 2 — concept layer + second quick win
  ├── Parametric circle animator (Tier C) — uses curve renderer
  ├── Bezier interactive (Tier D, first one) — uses curve renderer
  │     + draggable points
  │     Already a meaningful artifact on its own.
  └── Ship: a credible "two interactives + intro" page

Sitting 3 — the rest of the curve ladder
  ├── Hermite (drag tangent vectors — same primitives)
  ├── B-Spline (the local-modification reveal is the payoff)
  └── NURBS (add weight sliders to B-Spline) — last because it's
        literally B-Spline + a weight per point.

Sitting 4 (optional) — polish
  ├── History/context section (Tier A)
  ├── Address Bret Victor / LLM tension if relevant
  └── Mobile pass
```

The compounding move is in Sitting 1: the **curve renderer + draggable points** are shared infrastructure for everything in Tier D. Build them once, well, and the four curve interactives become *parameter changes*, not new code.

## Flow diagram — user experience

```mermaid
flowchart TD
    A[Land on page] --> B[1. Why CAD intro]
    B --> C[2. Vector vs Raster<br/>↻ zoom slider]
    C --> D[3. Curve as fn of u<br/>↻ play/pause θ]
    D --> E[4. Hermite<br/>↻ drag tangent arrows]
    E -- &quot;tangent magic numbers feel arbitrary&quot; --> F[5. Bezier<br/>↻ drag control points<br/>↻ degree slider]
    F -- &quot;but moving one point<br/>changes whole curve&quot; --> G[6. B-Spline<br/>↻ drag points<br/>↻ order slider]
    G -- &quot;circle still approximated&quot; --> H[7. NURBS<br/>↻ weight per point]
    H --> I[8. Synthesis: each is<br/>a special case of next]
    
    style C fill:#d4f1d4
    style D fill:#d4f1d4
    style E fill:#fff4cd
    style F fill:#fff4cd
    style G fill:#fff4cd
    style H fill:#fff4cd
```

Green = foundational interactives. Yellow = the curve ladder.

## PRD skeleton — fields to fill in before coding

I'd start a `prd.md` with these sections. Treat the bracketed bits as decisions you owe yourself before sitting 1:

- **Audience.** [Middle schoolers? EdTech conference attendees? Yourself as a learning rep? This changes EVERYTHING about depth and tone.]
- **Success criterion (one sentence).** Suggested: *"A learner with no CAD background leaves the page able to explain why NURBS exists in their own words."* That's a Feynman-style test.
- **Non-goals.** Not a CAD tutorial. Not a math class. Not an exhaustive history.
- **Tech constraints.** Single HTML file (or hub+standalones), CDN-only imports, no build step, GitHub Pages.
- **Dependencies (libraries).** [d3.js for the SVG/scaling? Or vanilla SVG? d3-drag is genuinely useful for the draggable points; the rest you can do without it.]
- **Visual style.** [Bartosz Ciechanowski-style minimal? Distill journal-style? Your own?]
- **Voice.** [Bret Victor straight-up earnest, or with your conversational warmth?]
- **Bret Victor / LLM disclaimer.** Front matter or footer? You flagged this in past work.
- **Out of scope.** Surfaces (the deck's slide 28 mentions Bezier/B-Spline/NURBS surfaces — DO NOT touch these in v1, they're 3D and 10x the complexity).

## Counter-perspectives (where I'd push back on this plan, including my own)

Genuinely worth considering, not just check-the-box:

1. **Is the curve ladder pedagogically right for the audience you actually have?** Hermite curves through NURBS is a *graphics-engineer-track* progression. For middle schoolers, the math notation alone (those summation formulas with binomial coefficients) is a wall. An honest alternative: cut Hermite + NURBS, focus on **just Bezier with a degree slider**, and spend the saved time on making that ONE interactive genuinely deep. That's closer to what Bartosz actually does — fewer concepts, more depth per concept.

2. **The history section may not earn its keep.** Without archival assets (SKETCHPAD video, photos of light pens, screenshots of early AutoCAD), a history section is just bullets-with-better-typography. Either commit to finding assets (Wikimedia, MIT archives, Computer History Museum) or cut the section. Half-baked history is worse than no history.

3. **The deck's framing isn't the only framing.** De Weck teaches CAD as an engineering tool: "creating geometrical representations." But a different lens — CAD as the **history of 'what is a curve, computationally?'** — might be more interesting and more universal. Engineers care about parts. Everyone cares about how computers draw shapes (think: SVG, fonts, video games, animation). The "engineering" framing might be limiting.

4. **Vanilla constraint vs. complexity trade.** I'm bullish on your single-file-no-framework principle, but be honest with yourself: by the time you have four curve interactives + a vector/raster zoom + a parametric animator + scrollytelling logic, a single HTML file is *maybe* 2500-3500 lines. That's manageable but not pleasant. Option 2 (hub + standalones) is the more honest fit for that scope, even though it's less narratively unified.

5. **You may be the wrong author for some of this.** The NURBS-handles-conics-exactly proof is genuinely a piece of math. If you're not 100% solid on it, a learner can tell. It might be more honest to either (a) reduce coverage to what you can teach with full conviction, or (b) make the page explicitly co-built with sources cited inline (Pomax's *A Primer on Bézier Curves* is the standard reference and is itself an explorable — worth linking to and possibly riffing on).

## Open questions before you build

1. **Audience?** The single most consequential decision. Middle schooler, conference attendee, or generalist-curious adult — which is this *primarily* for?
2. **Scope cut.** All four curves, or just Bezier deep? I'd lean toward "all four but proportional" — Bezier is 50% of the page, the other three are 15% each.
3. **Hackathon entanglement?** Is this a hand-built project, OR an input to your explorable generator, OR a benchmark for it ("can my generator produce something this good")?
4. **Voice question.** "Justin's voice" or "neutral pedagogical voice"? Your portfolio framing in past memory says lead with the exploratory voice — does that apply here?
5. **Dependencies.** OK with `d3.js` from CDN for drag interactions and scales? Or strict vanilla? d3-drag in particular saves real work.

If you want, I can take any one of these — most useful is probably the audience question + scope cut — and write the PRD draft from there. Or if you want to test the cheapest piece first, I'd write a focused PRD for *just* the Bezier interactive as a standalone page; that's the highest-information, lowest-risk first build.