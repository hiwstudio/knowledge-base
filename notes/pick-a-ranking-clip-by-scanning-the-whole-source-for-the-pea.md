---
title: Pick a ranking clip by scanning the whole source for the peak moment and then checking its frames, because title-based suggested windows and loudness scores both mislead
tags: all-tron, ranked, clip-selection, audio, qa
project: all-tron
agent: claude-code
confidence: high
created: 2026-11-24
updated: 2026-11-24
---

2026-11-24. The planner's "suggested window" per source was a guess from the video title. Re-picking R009/R014 with peak.py (whole-source scan; loudness plus rising engine pitch, or sharpness/motion/light for visual rankings) changed 9 of 10 windows.
The score alone also misleads: its loudest windows included an end card, a channel logo card plus end screen, and a cold-start idle with no rev. A quiet section once won because random pitch spread in quiet audio counted as "revving" - pitch is now only measured on frames near the clip's loudest.
Always: 2-3 sources per rank, review six frames + spectrogram per candidate, prefer the window where the car stays in frame while it revs (shift the window to keep it in frame), then re-pull a mid-frame of every rank from the finished render.
Fetch-by-section is slow or stalls on big 4K sources; cut the final clips from the scan cache instead (pad 1.5 s each side to match the fetch manifest's trim_in).
