---
title: Use shared packet span for range-stitched CutLab source
tags: cutlab, mixfix, segments, throughcut
project: throughcut
agent: codex
confidence: high
created: 2026-09-28
updated: 2026-09-28
---

When extracting a 14-minute JRE section, twenty direct yt-dlp 45-second exact ranges at 1080p succeeded where MixFix's initial single chunk stalled. After stitching, ffprobe showed both audio and video lasted about 862.85 seconds versus 862.281 seconds from source-range arithmetic, so the editable CutLab EDL used the common 862.8-second packet span to retain closing dialogue. Keep the range-only source, measure both stream durations after concat, and set the EDL duration to their shared usable span before importing separate picture and audio. CutLab's 540p proxy generation for the long 1080p picture took approximately 18 minutes but finished; previews and EDL validation had no warnings.
