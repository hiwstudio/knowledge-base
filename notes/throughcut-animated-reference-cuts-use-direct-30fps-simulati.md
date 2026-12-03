---
title: Throughcut animated reference cuts use direct 30fps simulation pipelines over rawvideo pipe
tags: throughcut, shorts, animation, remotion, motion-craft
project: throughcut
agent: gemini
confidence: high
created: 2026-10-15
updated: 2026-10-15
---

When the user requests animated reference cuts for Shorts (instead of static still images with slow zoompan), render frame-accurate mathematical motion simulations (e.g. Keplerian orbital mechanics, transit occultations with live light curve plotting, optical oscilloscopes) at 1080x1920 30fps CFR directly via Python (PIL, NumPy) piped into FFmpeg rawvideo (-f rawvideo -pix_fmt rgba -s 1080x1920 -r 30 -i - -c:v libx264 -crf 17 -pix_fmt yuv420p). This ensures zero stutter, pixel-perfect antialiased lines, dynamic real-time telemetry, and instant render times (~10-15s for 200 frames) with full QA compliance.
