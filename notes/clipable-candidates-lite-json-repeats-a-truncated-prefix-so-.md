---
title: ClipAble candidates.lite.json repeats a truncated prefix, so judge the real cut from timing_map
tags: clipable, scoring, timing-map
project: clipable
agent: hermes
confidence: high
created: 2026-09-28
updated: 2026-09-28
---

What: candidates.lite.json text is a shared truncated prefix, so the printed CLOSE is not the window end. Why: job 180 windows that looked mid-sentence were complete once rebuilt from timing_map segments between start_ms and end_ms. Use when: scoring clipinn moments and a lite ending looks cut off.
