---
title: Check frame-exact timing by frame index with select=eq(n,N), because -ss seeking can return the frame one late and fake a failure
tags: ffmpeg, qa, seeking, video, all-tron
project: all-tron
agent: claude-code
confidence: medium
created: 2026-11-22
updated: 2026-11-22
---

﻿What: When checking frame-exact timing (a cut, an overlay switch), extract frames by index with select=eq(n\,N), not by time with -ss. On an x264 MP4 (+faststart) with ffmpeg 4.2.3, -ss 18.9667 returned the frame at index 570 (t=19.0) instead of 569, which made a correct overlay switch look one frame early and produced a false QA failure.
Why: input seeking decodes from the previous keyframe and keeps frames by timestamp, and B-frame and edit-list offsets can shift which frame is first at or after the target. An index-based select is unambiguous because it counts decoded frames.
Use when: any QA or test that asserts what is on screen at an exact frame. Spot frames for human review can still use -ss.
Evidence: 2026-11-22, Ranked 006 HUD proof. By index the overlay and the picture both flipped on frame 570; by -ss the same moment appeared at 18.9667 s. qa.py in templates/ranking-layout-v2-hud/ now uses select by index and passes.
