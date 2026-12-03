---
title: Hold the last CutLab frame when source dialogue outlasts picture
tags: cutlab, audio, timing, throughcut, qa
project: Throughcut
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: The selected audio can continue after the video stream ends.
Why: Trimming the whole timeline to picture can remove a final syllable or sentence.
Use when: Compare source video and dialogue durations; if audio is longer, hold the last picture frame, extend dialogue, watermark, and score to the audio end, then sample the exact tail.
Evidence: The JRE #1041 source WAV ran 394 ms past picture, contained audible peaks, and CutLab revision 38 preserves it with a final still hold.
