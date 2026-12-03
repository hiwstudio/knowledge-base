---
title: FFmpeg zero-duration apad can silence later narration while duration and loudness checks pass
tags: ffmpeg, audio, narration, qc, hiw
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: On installed FFmpeg 4.2.3, apad=pad_dur=0 pads indefinitely, not zero samples. In a concat graph the first speech segment never ended, and a final trim kept only opening speech followed by silence.
Why: Runtime, decode and integrated loudness do not prove narration coverage; all passed on the defective HIW Good Mug review.
Use when: Inserting narration pauses. Omit apad for zero pauses or assemble finite PCM slices and explicit zero-sample gaps. Check energy per expected speech segment and transcribe the actual encoded MP4 against the locked script.
Evidence: r01/r02 silence began at 5.55769 seconds and continued to 32 seconds. Corrected review-r03 contains all 83 normalised script tokens including the Tuesday ending; encoded audio is -14.35 LUFS / -1.48 dBTP. See HIWstudio/longform-pilots/d1-the-good-mug/production/rebuild_review_r03.py and review-r03/rendered-transcript-check.json. ASR is coverage verification, not listening approval.
