---
title: Clock loudness-normalized narration by sample count before padding and trimming
tags: ffmpeg, audio, loudnorm, tts, qc, all-tron
project: all-tron
agent: codex
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: A dynamic loudnorm master in AL-0005 retained discontinuous filter timestamps. Duration-based apad/atrim produced 22,269,437 samples (463.946604 s), although the FFmpeg progress clock reported 464.03 s. Merely subtracting STARTPTS did not fix it.
Why: PTS-based trimming can cut actual samples when filter timestamps have gaps; a container duration/progress clock is not a PCM sample-count audit.
Use when: Mastering long-form narration. After normalization/resampling, use asetpts=N/SR/TB, apad=whole_len=<target samples>, atrim=end_sample=<target samples>; then count actual PCM samples. Never time-stretch speech just to conceal a filter-clock issue.
Evidence: AL-0005/rebuild-v2/tools/master-voice.py produced master v4 with exactly 22,273,600 samples at 48 kHz, 464.033333 s. All 47 ten-second raw-to-master windows correlate above 0.991, including the final spoken tail. This is waveform evidence, not a listening-approval claim.
