---
title: Clipinn section downloads hang on PATH ffmpeg 4.2 keyframe recode — pull format 18 then copy-cut
tags: clipinn, yt-dlp, ffmpeg, windows, warriors-at-war
project: warriors-at-war
agent: grok
confidence: high
created: 2026-08-23
updated: 2026-08-23
---

What: Clipinn --download-sections with PATH ffmpeg 4.2 (ImageMagick) hung at ~0.04x because --force-keyframes-at-cuts re-encodes the window instead of range-copying.
Why: Clipinn's yt-dlp must use PATH ffmpeg (Gyan 8 breaks googlevideo DNS). That PATH binary is 4.2.3, which transcodes section cuts. A 92s Helwani window sat 14+ min with a 1.5 MB .part that never grew.
Use when: clipinn stalls on 'downloading clip_N (Xs section)...' with a tiny .part. Kill it, yt-dlp -f 18 the full source (firefox cookies), ffmpeg -c copy the padded windows into projects/<name>/segments/cand_<start>_<end>.mp4, rerun. Render still uses the modern ffmpeg pin.
Evidence: prates-helwani-gkdt GKdtEhRgih8 2026-08-23; format-18 source 60.2 MB in 44s; three copy cuts; 3x 1080x1920 clips rendered.
