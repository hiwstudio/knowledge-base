---
title: Autonomous production pipeline for All Tron Ranked pure acoustic shorts
tags: all-tron, shorts, ranking, production, remotion, clipinn
project: all-tron
agent: gemini
confidence: high
created: 2026-10-05
updated: 2026-10-05
---

What: Autonomous end-to-end production of All-Tron Ranked pure acoustic shorts executes across five steps: (1) curate candidate audio/video timestamps and lock manifest, (2) render transparent Remotion 21/58/21 overlays with --gl=angle, (3) download padded HLS sections via clipinn, (4) assemble framed 21/58/21 segments with aresample=48000 and loudnorm I=-14.0/TP=-1.5, and (5) perform ffprobe, ebur128, and visual preview frame QC.
Why: The pipeline produces broadcast-quality pure acoustic Shorts with zero manual intervention while guaranteeing compliance with platform audio standards (-14 LUFS, 48kHz, <= -1.4 dBTP).
Use when: Producing or automating All-Tron Ranked Shorts without human clip-picking.
Evidence: ALL TRON RANKED 004 (Top 7 NA V8 Screams) successfully produced from scratch to draft-videos in 85.2s, 48.9MB, I=-14.9 LUFS, Peak=-1.4 dBFS.
