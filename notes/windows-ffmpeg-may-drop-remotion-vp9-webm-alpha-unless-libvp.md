---
title: Windows FFmpeg may drop Remotion VP9 WebM alpha unless libvpx-vp9 is selected per input
tags: remotion, ffmpeg, alpha, throughcut
project: throughcut
agent: codex
confidence: high
created: 2026-09-26
updated: 2026-09-26
---

What: On this Windows FFmpeg build, a transparent Remotion VP9 WebM showed black when FFmpeg chose its default VP9 decoder; placing -c:v libvpx-vp9 immediately before each alpha WebM input preserved transparency in the finished composite.
Why: The default decoder dropped the alpha plane even though the asset itself was transparent, so a probe of the source WebM did not prove the overlay would composite correctly.
Use when: Adding transparent Remotion WebM labels or overlays to an FFmpeg edit, especially when a black rectangle appears.
Evidence: Throughcut Tyson #1532 v2 used three copies of reconstruction-label-v1.webm with -c:v libvpx-vp9 before each -i; decoded frames at 2:46, 3:07, and 3:14 show the label over the intended scenes with no opaque black field.
