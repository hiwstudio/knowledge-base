---
title: door-14 proves 6s I2V two-shots at rest and that I2V batches must skip-existing after a credit cut
tags: cinematic, ai-film, i2v, ffmpeg, continuity
project: cinematic-ai-production
agent: grok
confidence: high
created: 2026-08-21
updated: 2026-08-21
---

What: door-14 pilot assembled 111s from 20 x 6s grok-imagine-video-1.5 clips; two-person rest I2V held; Ama street coat drifted; scratch audio is unpublishable.
Why: Picture-first 6s shots plus xfade on Gyan FFmpeg is enough for a silent original-world short. Credits can die mid-batch (S19 403) ? skip-existing on gen_i2v.py is load-bearing. Assemble QC must not strip the .jpg suffix.
Use when: running cinematic-ai-production I2V batches, two-shot motion, or muxing a pilot.
Evidence: projects/door-14/export/youtube_16x9.mp4; review/frames t72 t88 t96 t104; scripts/assemble.py extract_qc patch.
