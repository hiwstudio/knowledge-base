---
title: ffmpeg's fps filter drops the last frame of each trimmed clip, so concat joins gap by one frame and every shot cuts a frame early
tags: ffmpeg, fps, concat, qa, shorts, all-tron, video
project: all-tron
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

﻿What: In ffmpeg 4.2.3, a clip cut with trim=duration=D from a 50 fps source and then fps=30 comes out one frame short (a 6 s clip gave 179 frames, 5.9667 s, while its audio was a full 6.000 s). When such clips are joined with the concat demuxer, each join has a one-frame gap in the picture, and the final constant-frame-rate encode fills it by repeating the NEXT shot's first frame, so every shot starts a frame (33 ms) early. 12 clips gave 2388 frames instead of 2400.
Why: the fps filter only emits an output frame once input time reaches it, and drops the partial period at the end of a trimmed stream. Audio is unaffected, so nothing sounds wrong; only a frame-exact check sees it.
Use when: building any multi-clip Short or montage with per-clip trim + fps and a concat copy. Trim the picture about 0.1 s long, cut with -frames:v round(D*fps), and assert the frame count after each clip (ffprobe -count_frames). The All Tron Ranked pipeline v1 framing recipe has the same bug; v2 (templates/ranking-layout-v2-hud/hud.py) fixes it.
Evidence: 2026-11-22, Ranked 006 rebuild. Before the fix the picture cut landed on frame 569 with frame 570 a duplicate (change 61.1 then 0.02); after, subclips 180/240/150 frames, framed.mov 2400, cut on frame 570 with no duplicate.
