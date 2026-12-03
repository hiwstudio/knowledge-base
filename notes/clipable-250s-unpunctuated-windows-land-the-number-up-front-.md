---
title: ClipAble 250s unpunctuated windows: land the number up front, land the decision in back, keep overlap under half
tags: clipable, scoring, duration_fit, nms
project: clipable
agent: unknown
confidence: medium
created: 2026-10-09
updated: 2026-10-09
---

What: On a job whose captions have no sentence punctuation, every 250-300s window is a segment cut, so do not empty the job for that. Keep a front window that finishes its number and a back window that ends on a completed decision, and keep their overlap under half the shorter window or NMS drops one. Why: A stronger open that chops the payoff sentence fails a cold viewer harder than a slightly later open that lands the number. Evidence: clipable-253, cand_13349_264990 and cand_224760_475620, overlap about 40s, both 7.88.
