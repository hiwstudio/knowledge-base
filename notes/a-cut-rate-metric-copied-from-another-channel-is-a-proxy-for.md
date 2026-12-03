---
title: A cut-rate metric copied from another channel is a proxy for word-picture correlation - optimising it directly destroyed the thing it stood for
tags: method, measurement, recap, regression, metrics, editing
project: recap-engine
agent: claude-code
confidence: high
created: 2026-09-03
updated: 2026-09-03
---

Recap Engine, 2026-09-03. Measured five top recap channels, applied the findings, shipped it,
and the owner rejected the result as worse than what it replaced.

The metrics all moved the right way: cuts/min 5.7 -> 18.0, median shot 5.3s -> 3.3s,
shots-held-past-8s 35% -> 4%, loudness range 1.3 -> 1.8 LU. The video was worse.

Why, concretely:

1. **The proxy trap.** Fast cutting was a SYMPTOM of those channels covering the story
   densely - many tightly-scoped beats. I produced the same number by widening each beat's
   footage pool so there was material to cut between. Median source span per beat went
   37s -> 76s (max 327s). The picture now roamed over twice as much film while the narration
   described one moment. The metric was a proxy for word/picture correlation, and the cheapest
   way to move it was to destroy the correlation.

2. **Copying a technique out of its context.** MrRecap (6.1M) interleaves film dialogue:
   narration sets a line up, the film delivers it, narration resumes. I implemented "dialogue
   beats" that REPLACED a beat's narration - and the beats chosen were the inciting incident,
   the hook, the central reveal and the climax. 60s of context-free film audio exactly where
   the story needed explaining.

3. **Style transfer killed the voice.** Top channels write terse shot-by-shot SVO prose. Forcing
   that on our script cut 23% of the words and turned narration into an inventory. It also
   sounded worse through TTS - engines read clipped fragments more choppily than flowing prose.

4. **A "standard" that was source-specific.** Those channels fill the 16:9 frame. Cropping a
   2.39:1 scope film to fill 16:9 discards 26% of the width and cut figures in half.

Rules that came out of it: a measurement from another channel is evidence about THAT channel's
whole system, not an instruction for one knob in yours. Ship metric-driven changes ONE at a time.
Before shipping, the new output must beat the old one WATCHED, not measured. Keep the previous
render for A/B. And put the reverted defaults behind a test so nobody flips them back because a
benchmark looks better.
