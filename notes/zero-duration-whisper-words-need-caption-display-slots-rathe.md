---
title: Zero-duration Whisper words need caption display slots rather than deletion
tags: whisper, captions, cutlab, shorts, timebase
project: Throughcut
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

What: Faster-Whisper can emit a spoken word with start=end and the same start as its next neighbour; a positive-duration filter after next-start clamping silently deletes that word from captions.
Why: The audio/transcript can be complete while the caption time slot becomes zero. Throughcut’s Cox passage lost finish, can and crossed in the first caption plan.
Use when: Building word captions from ASR. Retain every intended transcript token, explicitly repair zero/duplicate display slots, clamp holds at the next word, and audit the final caption text against source and encoded dialogue. Keep raw ASR timing and label display repairs; never claim interpolation is a new acoustic measurement.
Evidence: Source tiny.en word times783.163367/783.163367(finish),804.923367/804.923367(can),808.723367/808.723367(crossed); minimum30ms monotonic display slots preserved their text in the Cox horizon Short. Source audio was unchanged.
