---
title: Split a short failed CutLab source tail into smaller ranges and validate both streams
tags: cutlab, youtube, segments, audio, throughcut, workflow
project: throughcut
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: A 59-second padded YouTube tail range returned video for the full interval but only 47.5 seconds of audio after a TLS pull error, so the exact final cut failed A/V coverage.
Why: A/V streams can truncate independently even when yt-dlp reports 100%; splitting the remaining 43.25-second segment into two 21.625-second ranges with 8-second handles gave enough overlap for each exact cut to validate.
Use when: A late or final CutLab source chunk repeatedly fails coverage; keep completed chunks, split only the failed interval, then validate picture and audio on each exact cut and the joined file.
Evidence: Dawkins #1366 60:39.75–61:23 tail debug showed video 59.27s/audio 47.55s; two shorter subranges passed `media_covers` and produced verified `exact/015.mp4`. `mixfix.research.cut_section` offsets are milliseconds.
