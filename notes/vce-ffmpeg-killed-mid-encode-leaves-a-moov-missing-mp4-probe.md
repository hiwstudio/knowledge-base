---
title: VCE ffmpeg killed mid-encode leaves a moov-missing mp4; probe then delete and resume
tags: viral-clip, ffmpeg, operator, windows
project: viral-clip-engine
agent: hermes
confidence: high
created: 2026-09-19
updated: 2026-09-19
---

What: If a Viral Clip Engine render is killed (agent_close / timeout) while ffmpeg still has capture_output open, the .mp4 is on disk but ffprobe fails with "moov atom not found". Compact can be valid while Cut reframe.mp4 is junk, or clip 03 is junk while 01/02 are fine.
Why: run_ffmpeg uses subprocess capture_output and -movflags +faststart, so moov is written at the end. A kill before exit always yields a fake deliverable.
Use when: cut-reframe or clip "exists" after a killed run.
Evidence: Pair 2 RoKKiT KiT iqjJqt1kZxA 2026-09-18. Corrupt source then corrupt Cut reframe.mp4 then corrupt clip 03. Probe, delete only the bad file, re-run so cache skips the good ones. Do not --redo.
