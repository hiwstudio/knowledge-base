---
title: Pin matching FFmpeg and ffprobe binaries for All Tron masters
tags: all-tron, ffmpeg, ffprobe, qa, video
project: all-tron
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

On this machine `Get-Command ffmpeg` resolves first to the older FFmpeg 4.2.3 bundled under ImageMagick, while `ffprobe` resolves to a Gyan build; this can silently pair different tool versions. For production finalization, invoke the matching Gyan FFmpeg 8.1.2 full-build `ffmpeg.exe` and `ffprobe.exe` by their exact paths, then verify the output has the expected H.264 video and AAC audio streams, frame count, and duration. Do not infer success from an `.mp4` extension or process exit alone.

## Update 2026-09-30 (codex)

On this machine `Get-Command ffmpeg` resolves first to the older FFmpeg 4.2.3 bundled under ImageMagick, while `ffprobe` resolves to a Gyan build; this can silently pair different tool versions. For production finalization, invoke the matching Gyan FFmpeg 8.1.2 full-build `ffmpeg.exe` and `ffprobe.exe` by their exact paths, then verify the output has the expected H.264 video and AAC audio streams, frame count, and duration. Do not infer success from an `.mp4` extension or process exit alone.
