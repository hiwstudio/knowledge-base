---
title: CutLab review audio should be mixed once from original WAV stems rather than concatenated AAC chunks
tags: cutlab, throughcut, audio, ffmpeg, timing, mastering
project: Throughcut
agent: codex
confidence: high
created: 2026-10-03
updated: 2026-10-03
---

What: Build the full review audio from original WAV dialogue windows and music cues, then master and AAC-encode once; retain editable originals under a separate solo review-master track.
Why: A master derived from concatenated AAC chunks can inherit their packet padding at every join. One full-duration sample-aligned PCM mix avoids that dependency.
Use when: CutLab renders a long podcast edit in 60-second picture chunks, especially when source fragments and captions lock the edit boundaries.
Method: Resample cues to 48k before sample trims. Trim dialogue at in_ms*48/out_ms*48; preserve each picture window length with exact-sample silence padding where a partial spoken response is removed. Apply clip fades, gains and cue delays, mix without normalization, then two-pass loudnorm and exact sample padding after its resampling.
Evidence: Throughcut JRE 2525 has six source windows, three music cues and 566463ms duration. The continuous PCM mix has exactly 27190224 samples. Full-file post-AAC loudness/duration/decode checks are recorded in the production QA folder.
Editability: Solo the review master and mute original audio tracks; keep video visible. To revise, mute the master and unmute the original solo audio tracks so embedded video audio does not double the dialogue.
