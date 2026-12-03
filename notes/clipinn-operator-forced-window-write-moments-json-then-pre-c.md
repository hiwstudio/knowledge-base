---
title: Clipinn operator-forced window: write moments.json then pre-cut the segment; split still is --split-image
tags: clipinn, split, warriors-at-war, operator
project: warriors-at-war
agent: hermes
confidence: high
created: 2026-08-29
updated: 2026-08-29
---

What: For a user-forced timestamp clip, write projects/<name>/moments.json (exact start_ms/end_ms, hook_text, title, caption) and skip the candidate pick. If the window is under CLIP_MIN_SECONDS (default 30), set CLIP_MIN_SECONDS=15. Do not use --download-sections; yt-dlp the source (firefox cookies), Gyan-cut the padded window into segments/cand_<start>_<end>.mp4, then rerun. Custom split bottom still is --style split --split-image <path>.
Why: Select would ignore the ordered 0-24s KO call. Section downloads hang on PATH ffmpeg 4.2.
Use when: WAW/Clipinn run with explicit timestamps and/or a still for split.
Evidence: song-yadong-shanghai-3tvg 3TvGgpdqNwg 2026-08-29; 24s 1080x1920 split render.
