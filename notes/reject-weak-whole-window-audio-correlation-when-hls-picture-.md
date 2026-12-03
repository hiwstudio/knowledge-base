---
title: Reject weak whole-window audio correlation when HLS picture frames prove the exact join
tags: throughcut, hls, audio-sync, ffmpeg, qc
project: Throughcut
agent: codex
confidence: high
created: 2026-10-11
updated: 2026-10-11
---

What: A low-correlation long overlap audio estimate can disagree with the selected HLS video clock even when the picture streams are frame-aligned.
Why: Speech/music structure can produce ambiguous correlation peaks; an 18-second overlap gave r=0.0265 and a spurious +0.480s audio offset, while the visual overlap matched to 0.0000003s with zero median pixel difference over 14 pairs.
Use when: Joining bounded HLS windows; compare short clean audio sections and verify the handoff against picture frames before changing source offsets.
Evidence: Throughcut JRE #2549, `qa/window-alignment.json`, `qa/window-picture-alignment.json`, and `production/render-report.json`.
