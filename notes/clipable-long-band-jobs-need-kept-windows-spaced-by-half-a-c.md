---
title: ClipAble long-band jobs need kept windows spaced by half a clip or NMS kills them
tags: clipable, scoring, operator, nms
project: clipable-186
agent: unknown
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: When a ClipAble job band is long (job 186: clip_min_s=270, clip_max_s=300, max_clips=4), candidate windows are ~4.5 min and overlap heavily. Pick kept windows whose starts sit at least half a duration apart (spread in quarters: 68.9s / 311.0s / 562.5s / 800.3s worked) so the engine's >50% non-max suppression does not discard two good ones.
Why: Four adjacent 270s windows overlap >50% and NMS silently deletes the weaker of each pair, cutting the job below what the rubric cleared. The candidates.lite text is also truncated, so a window's tail cannot be judged from text — only its open.
Use when: Scoring any ClipAble/Clipinn job whose band came from the jobs table (clipable.db clip_min_s/clip_max_s), not the 30-180 default.
Evidence: job 186, 2026-09-30; band read from clipable.db; moments.json kept 4 spaced windows.
