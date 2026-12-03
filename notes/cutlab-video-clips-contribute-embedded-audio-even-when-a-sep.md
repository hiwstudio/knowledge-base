---
title: CutLab video clips contribute embedded audio even when a separate dialogue stem exists
tags: cutlab, audio, throughcut, edl, mixing
project: Throughcut
agent: codex
confidence: high
created: 2026-10-03
updated: 2026-10-03
---

What: CutLab mixes embedded video AAC unless intentional audio tracks are solo. A separate dialogue WAV alone does not suppress the source audio.
Why: The render planner collects audio from eligible media assets. Muting the video track also hides its picture; leave video visible and non-solo and solo the intended audio.
When: Full editable podcast projects with source video plus separate dialogue/music stems.
Review mix: Keep originals muted below a solo mastered WAV. To revise sound, mute the master and unmute originals before remastering.
Evidence: Throughcut Hancock initial r13 doubled the voice; r14 isolated intended audio; final long r20 passed full decode at -14.33 LUFS / -1.40 dBTP after AAC.
Exact timing: Resample to 48k first, then pad and trim to duration_ms * 48 samples. Padding before final resampling produced a 49.563s asset for a 49.620s window.
