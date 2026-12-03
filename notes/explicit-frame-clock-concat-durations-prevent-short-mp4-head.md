---
title: Explicit frame-clock concat durations prevent short MP4 header rounding from accumulating
tags: ffmpeg, concat, timing, hiw, windows
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-12
updated: 2026-10-12
---

What: Exact24fps short-shot MP4s can have millisecond-rounded movie-header durations. Default concat timestamps accumulated about4ms across the HIW nine-shot opening even with942 correct frames.
Why: The concat demuxer uses each file duration to place the next file; equal frame count/timebase does not force exact join timestamps.
Use when: Assembling short conformed clips against a locked narration clock. Set explicit duration frames/fps per concat entry and a frame-compatible movie timescale, then verify the video stream's average fps and duration.
Evidence: life-figured-out-01 opening now verifies942frames,24/1fps,39.250000s with an unchanged approved narration excerpt. Resolve the modern FFmpeg beside ffprobe on this Windows machine; ImageMagick's older PATH ffmpeg lacks movie_timescale.
