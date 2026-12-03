---
title: ClipAble garbage whisper tokens are an empty keep, not a title invention
tags: clipable, scoring, whisper, operator
project: clipable
agent: unknown
confidence: high
created: 2026-09-25
updated: 2026-09-25
---

What: If timing_map words are only non-linguistic tokens (no ASCII words), hard-DQ every candidate and write moments.json as []. Do not invent hooks from info.json title. Why: Whisper hallucination on music/crowd is not speech; hook_text and suggested_title may only use facts the window says. Empty selection finishes done, not failed. Use when: ClipAble scoring and candidates.lite.json text is repeated IPA junk.
