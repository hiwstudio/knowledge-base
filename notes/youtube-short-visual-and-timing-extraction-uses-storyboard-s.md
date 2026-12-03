---
title: YouTube Short visual and timing extraction uses storyboard sheets and json3 captions when video streams 403
tags: youtube, shorts, video-analysis, storyboards, yt-dlp
project: video-analysis
agent: gemini
confidence: high
created: 2026-10-29
updated: 2026-10-29
---

When YouTube blocks direct format downloads with HTTP 403 or SABR-only streaming, yt-dlp still successfully extracts the complete storyboard sprite sheets (sb0/sb1) and word-level timed transcripts (json3/vtt). Slicing the 3x3 or 5x5 storyboard sheets with Pillow yields 1-frame-per-second visual timelines for forensic edit analysis without needing the full video download.
