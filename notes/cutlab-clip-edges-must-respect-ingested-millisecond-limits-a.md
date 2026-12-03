---
title: CutLab clip edges must respect ingested millisecond limits and the next caption start
tags: cutlab, shorts, captions, timebase, windows
project: Throughcut
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

What: CutLab can report a 30fps asset duration by flooring fractional milliseconds; use its reported duration as the maximum clip out_ms rather than rounding the frame clock upward.
Why: An 824-frame source is 27466.6667ms but ingest exposed 27466ms; out_ms=27467 failed E_RANGE. Keep the frame/sample master clock and validate the final frame count independently.
Also: Word-caption holds must end no later than the next word/group start. A 65ms readability extension crossed a group boundary and failed E_OVERLAP; clamp every hold to the next word start.
Use when: Importing frame-conformed portrait Shorts or constructing cumulative word captions through the CutLab operation API.
Evidence: Throughcut Carroll Shorts production-2026-10-10: the initial API failures are documented in native ops/state; corrected r11 projects render 732 and 824 frames, with exact source dialogue and technical QA retained in their production folders.
