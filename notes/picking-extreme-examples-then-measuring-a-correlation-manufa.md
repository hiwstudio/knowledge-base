---
title: Picking extreme examples then measuring a correlation manufactures the finding: verify on an unselected sample before trusting it
tags: method, analysis, statistics, research, clip-selection
project: idea-lab
agent: claude-code
confidence: high
supersedes: short-form-clip-channels-win-on-claim-selection-not-editing-
created: 2026-08-04
updated: 2026-08-04
---

What: Analysed KOReels (boxing shorts). Chose 3 videos deliberately spanning the extremes —
two ~4.7M hits and a 34k flop — measured them, and found a clean story: the hits had 0-1 cuts,
the flop had 7, so "the product is clip selection, not editing."

Then measured 19 more from the same channel. The finding evaporated:

    including my 3 chosen videos, age>=7d, n=16:  r(log views, cuts/sec) = -0.56
    EXCLUDING them,               age>=7d, n=13:  r(log views, cuts/sec) = -0.05  (t=-0.18)

The correlation was almost entirely the three points I had picked *because* they were extreme.
Selecting on the outcome and then measuring association with that outcome is circular; the
effect size it produces is a property of the selection, not of the channel.

The companion hook claim died the same way. From n=3 I concluded "hits open mid-claim, flops
open on the interviewer's question." In the wider sample the 722k and 509k videos both open
with an interviewer question, and the worst performer opens mid-claim.

What survived: the *format description*, because that is observation not inference — split
screen, recognisable face talking on top, archive footage paying off the claim below, one
yellow all-caps word on the seam, verified across 22 videos. Descriptions generalise from a
small sample; causal claims do not.

Also required: control for age before ranking by views. Shorts accumulate for ~1-2 weeks, so a
video uploaded today sits at the bottom of a view ranking regardless of quality. One of the
original "flops" was 0 days old.

Use when: any time a channel, competitor, or A/B result is analysed by eyeballing a handful of
examples — Idea Lab runs, clip scoring, retention research, thumbnail comparisons. Pick the sample
BEFORE looking at the outcome, or measure the whole set.

Rule of thumb adopted: n=3 supports "here is what they do", never "here is why it worked".

Evidence: idea-lab/runs/koreels.csv, idea-lab/runs/meta.txt, card at idea-lab/runs/koreels-card.md
