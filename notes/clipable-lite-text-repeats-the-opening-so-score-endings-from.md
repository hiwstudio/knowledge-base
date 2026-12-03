---
title: ClipAble lite text repeats the opening, so score endings from the timing map
tags: clipable, scoring, timing_map
project: clipable
agent: hermes
confidence: high
created: 2026-10-11
updated: 2026-10-11
---

candidates.lite.json truncates from the start, so windows that share a start look identical. Reconstruct each window from timing_map segments before scoring payoff or a mid-sentence end.
