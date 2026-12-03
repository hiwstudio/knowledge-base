---
title: A single channel's view counts span 100x on one format in one period, so rank a small-n content experiment on retention, never on views
tags: method, measurement, experiment-design, youtube, statistics, clipping
project: idea-lab
agent: claude-code
confidence: medium
created: 2026-08-26
updated: 2026-08-26
---

Designing the 9-video pilot for idea-lab/idea-bank/longform-clips-pilot-spec.md.

The variance is measured, not assumed. @jr86vn26's podcast era is 13 videos, one channel,
one format, one 3-week window, one operator - and the views span 111 to 292,000. Roughly
2,600x end to end, with 8 of 13 under 500 and 5 over 25,000. Nothing about the production
differed across that spread.

So at n=3-5 per arm, views cannot separate a good arm from a lucky upload. An arm ranking
built on view medians at that n is reporting which arm caught an impression surge, and it
will reverse on the next batch.

Rank on average view percentage instead. It is content-mediated rather than
algorithm-mediated, so it stabilises at far lower n, and for a format question - does this
cut hold - it is the thing actually being asked. CTR second, once impressions clear ~1,000
per video. Views reported as directional only, never as the decider.

This is the same failure family as [[picking-extreme-examples-then-measuring-a-correlation-manufa]]
but a distinct mechanism: there the selection manufactured the correlation, here the raw
outcome variance swamps the effect at achievable n. Both end with a confident number that
reverses on an unselected sample.

Corollary for experiment design generally: before spending slots on an arm, check whether
the observational record already answers it. The pilot's original raw-excerpt arm was cut
because 8 assembly channels across 697 videos sit at a 292,000 median-of-medians against
one raw-excerpt channel at 5,800 - a 50x gap that 5 videos could neither resolve nor
overturn. Spend the slots on the live unknown instead.
