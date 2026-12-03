---
title: Verify source video audio track stream language before mastering dialogue
tags: audio, production, ffmpeg, throughcut, whisper
project: throughcut
agent: gemini
confidence: high
created: 2026-10-30
updated: 2026-10-30
---

When working with multi-stream or localized episode source files, the default audio stream (0:a:0) may be an international dub or translated track (e.g., Polish) rather than the original broadcast language. Always inspect audio streams with ffprobe (-show_streams -select_streams a) for language tags and track layout, check for companion files like english-*.mp4, or run a fast 5-second Whisper language probe before locking dialogue extraction and proceeding to mixing and mastering.
