---
title: Cut vertical Shorts from a 16:9 explainer with the whole frame in the window, because the Ranked crop clips on-screen graphics
tags: all-tron, shorts, cuts, ffmpeg, layout, explainer
project: all-tron
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

﻿What: The Ranked HUD window crops 16:9 sources to about 80% of the width (1023 of 1280 px). Explainer masters carry authored graphics with labels near the edges (a "FUNCTIONAL SCHEMATIC - NOT TO SCALE" note at the bottom left, telemetry dials in the corners of event footage), so that crop would clip them. templates/ranking-layout-v2-hud/cut.py puts the master's whole frame in a 1080x608 window instead. For the cut points, use the episode's word timings (captions-v4.json, voiceover/timing-liam-v4-v1/timing-map.json) rather than SRT cues, which break mid-sentence, and prefer a shot boundary from shotlist.json.
Why: a centre crop is fine for free-form footage and wrong for mixed footage and diagrams.
Use when: building any vertical Short from a 16:9 master that carries on-screen text, schematics or telemetry.
Evidence: 2026-11-22, Cuts C1 (Roadster, 27.9-55.9 s, exactly shots S04-S06) and C2 (Jesko opening, 0-26.4 s); both pass render QA. See production/cuts/publish-notes.md.
