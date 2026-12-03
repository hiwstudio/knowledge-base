---
title: Native CutLab joins need single-frame black tests even when the EDL has no gaps
tags: cutlab, ffmpeg, qc, video, all-tron
project: all-tron
agent: codex
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: An EDL without timing gaps and a complete picture frame count can still contain isolated pure-black join frames in native CutLab output.
Why: Overlay EOF/rounding can leave a black frame at a picture boundary; blackdetect with a nonzero duration misses single-frame flashes.
Use when: Inspect every cut before/after frame and run blackdetect=d=0:pic_th=0.999:pix_th=0.01. Repair only verified pure-black gaps on the original fps clock; never remove intentional dark graphic frames or retime narration.
Pattern: Normalize pixel range, blackframe metadata select below 99.9 percent black, then fps=30:start_time=0:round=near with input -reinit_filter 0. Mixed full/limited-range native chunks otherwise risk stateful fps resets. Copy narration AAC unchanged.
Evidence: AL-0005 CutLab r94 joinfix has 13,921/13,921 frames, 464.033333 seconds, zero black intervals, no critical freezes, and 47 AAC/master waveform windows minimum correlation 0.9998076. All 88 midpoints and 174 cut-boundary samples inspected. No shared engine code modified.
