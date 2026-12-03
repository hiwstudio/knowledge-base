---
title: Fresh formats and an alternate decoder can establish upstream camera corruption
tags: video, source, qa, throughcut, repair
project: throughcut
agent: codex
confidence: high
created: 2026-10-17
updated: 2026-10-17
---

What: When a freshly downloaded official HLS window and an alternate VP9 format both reproduce the same visible camera distortion, and an older independent FFmpeg decoder agrees, replacing cached files cannot restore the original picture.
Why: This distinguishes an upstream recorded-camera fault from a failed local chunk, seek artifact or current-decoder regression. Successful stream probes, audio validation and black-frame scans alone can still pass a visibly corrupted image.
Use when: Before repeatedly downloading an entire source or concealing unexplained defects. Acquire only a bounded overlapping window, compare formats/decoders and sample the entire current master for other damaged intervals.
Repair: With owner authorization to fix/publish, use scene-matched documented reference cutaways while preserving the complete audio and timing, or make a coherent explicitly recorded editorial trim. Do not claim recovered original camera pixels or use unrelated imagery.
Evidence: Throughcut Richard Dawkins1366 repair-2026-10-17 contains fresh1080p HLS, a40s VP9 sample, older-decoder frame and comparisons. Camera distortion recurred around109–161s and194–210s of the existing master. The2019 episode itself acknowledges technical difficulty.
