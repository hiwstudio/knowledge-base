---
title: ContentReward long-form action clipping: brief duration limits and seamless multi-play concat
tags: contentreward, cod-mw4, action-clipping, ffmpeg, audio
project: contentreward
agent: gemini
confidence: high
created: 2026-11-03
updated: 2026-11-03
---

In Content Rewards Call of Duty MW4 Multiplayer Launch Clipping (`cod-mw4-mp-launch-2026-10-27`), the brief (Cite C43) requires a minimum length of 10s with no maximum stated. The engine's `campaign_rules.engine.json` had a default `max_duration_s: 30.0`. Updating `max_duration_s: 60.0` enables long 30s-40s clips while maintaining 11/11 brief compliance.

To extract maximum gun action from `TopPlaysFinalists102726_16x9.mp4`:
1. Play 09 (144.0s-182.0s, 38.0s) provides unbroken single-take M4 assault rifle gunplay from Domination Water Tower through warehouse breach to a 7-kill streak.
2. Plays 19-21 (370.77s-411.86s, 39.1s) can be joined seamlessly using FFmpeg select to strip out 1-second black inter-play pauses (`between(t,...)`), creating a continuous multi-weapon clutch montage (Dome sniper -> S&D 1v2 -> street assault rifle) with zero PTS gaps.
