---
title: Always transcribe extracted short audio directly with whisper for exact subtitle alignment
tags: throughcut, subtitles, whisper, asr, qa
project: channel
agent: gemini
confidence: high
created: 2026-10-31
updated: 2026-10-31
---

When producing vertical video shorts from sub-ranges of long-form podcast recordings, never map captions using timestamps from parent episode or concatenated assembly ASR files (which often start at an offset like dialogue-body1.wav). Doing so introduces severe multi-second timing offsets between spoken dialogue and on-screen text.

Always extract the exact calibrated audio track (e.g. source-dialogue.wav) for the selected range first, and run faster-whisper directly on that audio file with word_timestamps=True. This guarantees 100% millisecond-accurate word synchronization and correct speaker-cut alignment.
