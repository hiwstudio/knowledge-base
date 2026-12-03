---
title: A rule-based classifier's fallback category must never be one that auto-rejects - 84 percent of a source got silently binned because 'no match' returned the bottom tier
tags: classifier, heuristics, clip-selection, bugfix, method, recap-lab, shorts
project: recap-lab
agent: claude-code
confidence: high
created: 2026-08-10
updated: 2026-08-10
---

﻿Found 2026-08-10 while validating the Recap Lab engine's clip selection on a third source.

A rule-based classifier that ends with `return DEFAULT_CATEGORY` must never have a REJECTING
category as that default, or "no rule matched" silently becomes "this is bad".

Concrete numbers. subjects.classify() tiered clip candidates 0-20 and anything scoring <= 2 was
auto-rejected before download. `process` scored 2 (genuine bottom-decile content: cooking with no
incident) AND was the fallback return. On a 21-minute source about digging a survival shelter
under 10ft of snow:

  BEFORE: 379 windows -> 319 tagged `process` (84%) -> 46 survive -> 3 shortlisted,
          all clustered in minutes 13-16 of a 21-minute video
  AFTER : 379 windows -> 279 tagged `unknown` (not rejected) -> 265 survive -> 8 shortlisted,
          spread across minutes 11-20, and 3-4 were genuinely publishable

The fix is one line plus a tier: add `unknown` scoring mid-range (8/20, above the reject line),
return that instead. `process` keeps its own regex and its score of 2 — it just stops being the
catch-all. The engine now surfaces unmatched candidates for a human instead of binning them.

Why this was invisible: the shortlist still looked plausible. It returned 3 real moments and the
top pick was excellent, so nothing looked broken - it just looked like a low-yield source. I had
already started concluding "one publishable clip per source" as a property of the FOOTAGE. It was
a property of my fallback. Always tally the class distribution before drawing a yield conclusion:
if one class holds >70% of items, check whether it is the fallback.

Two sibling bugs found in the same session, same root shape - a broad pattern standing in for a
narrow concept:
  - `failure` matched bare `car|truck|engine|stuck` anywhere in a 20-55s window, so 7 of 8
    shortlisted moments came back "failure" including a drive to church and a successful hunt.
    Fix: require a failure STATE near the noun (`car ... won't|dead|broke`).
  - `gear` matched bare `pack`, so "pack this wall" (packing snow) read as gear-talk.
    Fix: `(my|the|his) pack`.

Generalisation: in an ordered first-match classifier, put DISQUALIFIERS first (they are decisions,
not weak positives), keep every pattern narrow enough that it names its concept, and make the
fallback neutral. A 55s window will contain some word from almost any broad pattern.

Path: channel/channels/recap-lab/engine/subjects.py (+ selftest.py test_subjects)
