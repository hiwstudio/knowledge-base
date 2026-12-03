---
title: 9:16 teasers from 16:9 I2V need per-shot x crop; two-shots collapse to the clasp
tags: cinematic, ai-film, vertical, ffmpeg, crop
project: cinematic-ai-production
agent: grok
confidence: high
created: 2026-08-21
updated: 2026-08-21
---

What: door-14 9:16 is a cut-down teaser with per-shot x_frac crop; a 16:9 two-shot cannot keep both faces, so the vertical beat is the clasp.
Why: Landscape I2V scaled to cover 1080x1920 is a vertical strip. Side-by-side blocking lives outside that strip. Street shots need x_frac toward the subject (bikes 0.72), faces want ~0.42-0.50.
Use when: packing a cinematic-ai-production 9:16 teaser from 16:9 Imagine clips.
Evidence: projects/door-14/export/vertical_9x16.mp4 44.6s; frames_9x16 v00-v07; scenes/teaser.yaml; scripts/pack.py.
