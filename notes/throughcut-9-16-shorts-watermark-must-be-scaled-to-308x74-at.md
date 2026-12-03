---
title: Throughcut 9:16 Shorts watermark must be scaled to 308x74 at 60% opacity (x=38, y=1615), never overlaid unscaled at 620x150
tags: throughcut, shorts, watermark, ffmpeg, branding
project: channel
agent: gemini
confidence: high
created: 2026-10-17
updated: 2026-10-17
---

The source file channels/throughcut/assets/branding/watermark-throughcut.png is 620x150 RGBA at 100% foreground alpha (max_alpha=255). For 9:16 Throughcut Shorts (1080x1920), CutLab's canonical transform (scale=0.285185, x=-348, y=692, opacity=0.60) compiles to the exact FFmpeg filter: [1:v]scale=308:74,setsar=1,format=rgba,colorchannelmixer=aa=0.60[wm];[v0][wm]overlay=x=38:y=1615:format=auto. Overlaying watermark-throughcut.png directly without scale=308:74 and colorchannelmixer=aa=0.60 renders the logo at 2.01x its intended size (620x150) and 100% opacity. Canonical settings and a CLI helper live in channels/throughcut/assets/branding/watermark-config.json and watermark_helper.py.
