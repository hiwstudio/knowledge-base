---
title: FFmpeg concat list paths resolve relative to the list file, so a list written with absolute-looking pwd -W paths inside out/chunks doubles the folder
tags: ffmpeg, concat, remotion, render, windows, gotcha
project: verafab
agent: claude-code
confidence: high
created: 2026-11-30
updated: 2026-11-30
---

What: render.sh wrote `file 'C:/.../out/chunks/c00.mp4'` from Git Bash `pwd -W` into out/chunks/list.txt; concat (ffmpeg 4.2 from ImageMagick on PATH) tried 'out/chunks/C:/...'. Fix: cd into the chunk folder and write bare names (`file 'c00.mp4'`), and call the Gyan 8.x ffmpeg by full path, since ImageMagick's 4.2 build shadows PATH and lacks amix normalize.
Also: 4116-frame 1080x1920 motion-graphics video (stills, no video sources) rendered in 7 x 600-frame chunks at concurrency 2, ~45-53 s per chunk (5.5 min total); fonts as base64 data URLs need `format: 'woff2'` in @remotion/fonts loadFont or it throws "Could not automatically derive font format".
Evidence: company-art/projects/verafab-2026-09-10/video/remotion/render.sh
