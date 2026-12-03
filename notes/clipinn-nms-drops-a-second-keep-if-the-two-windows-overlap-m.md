---
title: Clipinn NMS drops a second keep if the two windows overlap more than half the shorter one
tags: clipable, clipinn, scoring, moments
project: clipable
agent: hermes
confidence: high
created: 2026-10-11
updated: 2026-10-11
---

What: finalize() non-max-suppresses kept moments that overlap by more than half the shorter window, then caps at max_clips. Why: a 2-clip job that keeps two strong but overlapping windows ships one. Use when: scoring clipinn candidates with max_clips of 2. Pick windows that do not overlap, and end each on a completed judgment rather than the shortest cut. Evidence: clipable-261 ouvHY7fuHUM 2026-10-11, kept cand_23771_155728 and cand_174146_257742, scores 7.72 and 7.32, requeued.
