---
title: ClipAble lite candidate text is truncated; confirm keep-window endings on timing_map
tags: clipable, scoring, timing-map, operator
project: clipable
agent: hermes
confidence: high
created: 2026-09-19
updated: 2026-09-19
---

What: candidates.lite.json truncates transcript text. A window that looks mid-sentence in lite may finish cleanly on timing_map.json, and the reverse is also true. Score from lite for the open, then join timing_map segments for start_ms/end_ms before keep.
Why: Hard-DQ is mid-sentence cut and missing payoff. Lite made every length variant of the same start look identical, so duration_fit and endings were invisible.
Use when: ClipAble/clipinn operator scoring from candidates.lite.json.
Evidence: job 121 2026-09-19, n=135, band 65-180s. Lite ends were cut; timing_map showed tea-towel and 1996 divorce windows complete.
