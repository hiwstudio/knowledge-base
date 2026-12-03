---
title: Enforce setsar=1 on all concat pieces and non-overlapping centiseconds in ASS captions to prevent watermark drop and stacked subtitles
tags: ffmpeg, throughcut, shorts, subtitles, watermark
project: throughcut
agent: gemini
confidence: high
created: 2026-10-16
updated: 2026-10-16
---

When concatenating cropped 1080p podcast camera pieces (crop=608:1080:...,scale=1080:1920) with 1080x1920 animated reference cutaways in FFmpeg's concat demuxer:
1. Always append ,setsar=1 to every camera piece before concatenation. Without ,setsar=1, 608:1080 -> 1080:1920 carries SAR 1216:1215 while 1080x1920 motion segments carry SAR 1:1. At the first SAR change boundary, FFmpeg reinitializes downstream filtergraphs (overlay, subtitles), which drops any single-frame PNG watermark input unless -loop 1 -framerate 30 and shortest=1 are also supplied.
2. When building cumulative 2-3 word ASS captions (BorderStyle=1), clamp the final step's end time in each cluster to <= next_cluster_start and enforce monotonic non-overlapping centisecond timestamps (st_cs >= prev_end_cs) so libass never stacks two caption lines vertically during rapid speech transitions.
