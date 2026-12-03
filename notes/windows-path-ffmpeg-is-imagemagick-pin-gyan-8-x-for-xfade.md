---
title: Windows PATH ffmpeg is ImageMagick; pin Gyan 8.x for xfade
tags: cinematic, ffmpeg, windows, mode2
project: cinematic-content
agent: grok
confidence: high
created: 2026-08-13
updated: 2026-08-13
---

What: On this Windows machine shutil.which("ffmpeg") returns ImageMagick 58.x, which has no xfade filter. Mode 2 assembly must pin Gyan FFmpeg 8.x (WinGet full build) before PATH.

Why: thearcc-glass-pool first render died at xfade after Ken Burns clips were already written.

How: projects/thearcc-glass-pool/scripts/render_mode2.py prefers Gyan path over PATH.
