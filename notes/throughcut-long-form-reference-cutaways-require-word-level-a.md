---
title: Throughcut long-form reference cutaways require word-level ASR alignment, native 1080p layout, and motivated broadcast motion
tags: throughcut, long-form, motion, asr, graphics
project: throughcut
agent: gemini
confidence: high
created: 2026-10-20
updated: 2026-10-20
---

When inserting reference cutaways into Throughcut long-form videos: (1) Never approximate timestamps; align cut in/outs directly to word-level timestamps in source-asr.json (word['start'] - window['source_start']) so the visual enters and leaves precisely on the spoken concept. (2) Explanatory diagrams must be built at native 1920x1080 with explicit text bounding-box collision detection and line wrapping to prevent text overlapping and unsharp scaling. (3) No reference cuts should remain static; apply motivated broadcast motion (slow cinematic push-in, horizontal tracking pan, scale reveal, orbital drift) rendered from 4K source plates.
