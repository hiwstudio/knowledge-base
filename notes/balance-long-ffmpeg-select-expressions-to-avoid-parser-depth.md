---
title: Balance long FFmpeg select expressions to avoid parser-depth failures
tags: ffmpeg, qc, video, windows
project: all-tron
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: A 168-term left-deep eq(n,frame)+... FFmpeg select expression failed with Error while parsing expression; a balanced binary sum of the same terms succeeded.
Why: Balancing reduces expression nesting depth. Parser-depth is the likely mechanism; no universal numeric limit was established, so do not call this a shell-escaping or frame-number fault without evidence.
Use when: Extracting every first/middle/last frame or both sides of many video cuts in one decode pass.
Evidence: All Tron AL-0006 inspect-export.py extracted 168 exact authored frames into seven chronological sheets after recursively balancing the sum. The same FFmpeg binary, frame indices, quoting and input were retained.
