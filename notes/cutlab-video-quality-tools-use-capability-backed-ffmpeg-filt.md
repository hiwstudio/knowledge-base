---
title: CutLab video quality tools use capability-backed FFmpeg filters
tags: cutlab, video, quality, effects, ffmpeg
project: CutLab
agent: codex
confidence: high
created: 2026-09-22
updated: 2026-09-22
---

CutLab video repair tools fit the existing capability-effect path: hqdn3d for noise reduction, one-pass deshake for stabilization, deflicker size 5 mode am for flicker reduction, unsharp for detail enhancement, and tmix weighted 1 2 1 for motion blur. Keep them explicit revisioned EffectRef entries and label exact preview/export as authoritative. Smoke every filter with the machine's real FFmpeg because optional filter availability and syntax vary by build.
