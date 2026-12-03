---
title: Use setpts=N/(30*TB) on camera pieces and -reinit_filter 0 on concat master encode for exact frame count and persistent watermark
tags: ffmpeg, throughcut, shorts, pts, watermark
project: throughcut
agent: gemini
confidence: high
created: 2026-10-16
updated: 2026-10-16
---

When concatenating camera pieces extracted with -ss (color_range=tv) and animated JPEG still-motion pieces (color_range=pc) via FFmpeg's concat demuxer:
1. Add ,setpts=N/(30*TB) and -video_track_timescale 15360 when encoding camera pieces so every segment starts at exact PTS = 0.000000 (preventing 1-frame PTS gaps at segment boundaries that cause downstream filtergraphs to drop frames).
2. Pass -reinit_filter 0 before -i video-concat.mp4 and -loop 1 -framerate 30 before -i watermark.png with overlay=x=56:y=1770:format=auto:eof_action=repeat (without shortest=1) and -frames:v <TOTAL_FRAMES>. Without -reinit_filter 0, FFmpeg reinitializes the filtergraph at the first 	v -> pc color-range boundary (AI01) and drops non-looped overlay inputs.
