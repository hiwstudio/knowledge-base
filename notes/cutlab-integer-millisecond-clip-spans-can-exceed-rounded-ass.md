---
title: CutLab integer-millisecond clip spans can exceed rounded asset duration by one millisecond
tags: cutlab, video, timing, windows
project: all-tron
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-10-14
---

What: CutLab rejected ten exact-frame clips because an absolute integer-ms timeline span was one millisecond longer than its rounded asset duration.
Why: round(end)-round(start) can differ from round(end-start), even when both map to the intended30fps boundaries.
Use when: Importing exact-frame conformed footage; add a separately named one-frame editor post handle only where required, keeping delivery picture and continuous narration untouched.
Evidence: All Tron AL-0007 API422 E_RANGE out_ms6334 versus asset6333; cutlab-asset-map.json records editor-only handles.
