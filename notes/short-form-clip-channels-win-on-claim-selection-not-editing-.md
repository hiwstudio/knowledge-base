---
title: Short-form clip channels win on claim selection, not editing: open mid-accusation, pay the claim off visually, cut before resolution
tags: shorts, clip-selection, retention, hooks, technique
project: idea-lab
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

What: Measured 3 shorts from KOReels (boxing interview clips, 10.2k subs) — two at ~4.7M views,
one at 34k — with idea-lab/watch.py.

The hits have LESS editing than the flop:
  4.78M -> 33.6s, 1 cut     (0.03 cuts/sec)
  4.66M -> 7.5s,  0 cuts    (0.00)
  34k   -> 30.6s, 7 cuts    (0.23)

Three things separate hit from flop, all in selection and framing, none in the edit:

1. Hits open INSIDE the claim ("The two of them he definitely cheated. I got proof").
   The flop opens on the interviewer's setup question ("Is it just cuz of money?").
2. Hits are split-screen with a recognisable face TALKING on top and archive footage that
   pays off that exact claim underneath, same instant. The flop has no talking head — both
   panes are unrelated B-roll.
3. Hits end BEFORE the claim resolves. The 8s one cuts on "...when I do my documentary—".
   10,000 comments on 8 seconds of video; the flop got 13.

Caption style throughout: one all-caps yellow word centred on the split seam.

Why it transfers: the mechanism is an unresolved assertion plus instant visual proof, which is
format-independent. The zero-cut part does NOT transfer — it works only because the raw clips
are inherently dramatic (real feuds, known faces). Applied to narrated history content, removing
cuts just produces a slideshow.

Watch out: 10.2k subs against 4.7M views (~460x) means algorithmic reach with no audience
retained. Copy the hook mechanics, not the channel model. Their footage sourcing (podcast +
broadcast fight footage) is a copyright exposure, not a strategy.

Use when: designing any short-form hook, clip-selection rule, or split-screen template
(CutLab, Viral Clip Engine, Warriors at War, mackexplains7).

Evidence: idea-lab/runs/koreels-*/ (frames, transcripts, stats.json), card at
idea-lab/runs/koreels-card.md
