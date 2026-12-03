---
title: WAW GLORY Kwasi trial: Clipinn section-download hung; full yt-dlp + Gyan-cut then render
tags: clipinn, waw, glory, yt-dlp, ffmpeg, kickboxing
project: warriors-at-war
agent: grok
confidence: high
created: 2026-09-08
updated: 2026-09-08
---

What: Clipinn --download-sections hung on the 17s GLORY Kwasi window (UzSPhRyurMI). Full-source yt-dlp (firefox cookies, 147s 720p H.264) + Gyan 8 cut of the padded window into segments/cand_54800_87760.mp4, then clipinn render, produced a clean 1080x1920 30fps file.

Why: Same machine failure as the forced-window lesson. Section downloads are not reliable here; for short official interviews, downloading the whole file is cheaper than waiting.

Use when: WAW/Clipinn operator run hangs at "downloading clip_XX (Ns section)". Kill it, yt-dlp the source, Gyan-cut pad 1.5s, drop into segments/<candidate_id>.mp4, rerun.
