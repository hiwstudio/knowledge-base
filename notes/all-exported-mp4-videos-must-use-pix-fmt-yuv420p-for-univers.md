---
title: All exported MP4 videos must use -pix_fmt yuv420p for universal player compatibility
tags: throughcut, ffmpeg, encoding, video, compatibility
project: channel
agent: gemini
confidence: high
created: 2026-11-01
updated: 2026-11-01
---

What: All exported MP4 video files for Throughcut and social platforms must explicitly specify `-pix_fmt yuv420p` in FFmpeg. Omitting it when using complex filters (like `ass` subtitles or `overlay`) causes FFmpeg to default to `yuv444p` (High 4:4:4 Predictive profile), which breaks playback on Windows Media Player, "Movies & TV", QuickTime, iOS, Android, and web browsers with error 0xc00d5212 or 0xc00d36e5.
Why: Standard hardware decoders and OS media frameworks (Media Foundation, AVFoundation) only support 8-bit 4:2:0 chroma subsampling (`yuv420p`). 4:4:4 chroma subsampling is an uncompressed/studio format incompatible with standard consumer media stacks.
Use when: Writing any FFmpeg render, filter-complex, overlay, or transcode script for Shorts, video drafts, or publication masters. Always add `-pix_fmt yuv420p` to Gate 1 QA checks.
Evidence: Five Throughcut master review MP4s failed playback on Windows Media Player; ffprobe confirmed `pix_fmt: yuv444p`. Transcoding to `yuv420p` with `-c:v libx264 -pix_fmt yuv420p` immediately restored full compatibility.
