---
title: A filtered Fish catalog miss does not make a saved voice unavailable
tags: fish-audio, voiceover, all-tron, api
project: all-tron
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: A title/language-filtered Fish model-list page can omit an already-approved voice; check the saved ID with documented GET /model/{id} before declaring it unavailable or changing voices.
Why: Filtered/paged discovery is not a direct identity-availability test. Exact lookup also exposes state and takedown flags without sending script text.
Use when: Resuming All Tron narration with an approved Fish reference ID. Match returned _id and metadata, then send that ID explicitly as TTS reference_id.
Evidence: AL-0006 on 2026-10-13: filtered Alex/en page omitted 855c6a08b30b43e29ec0f91b8f94d9f5; direct GET returned HTTP 200, Alex-young Male American, trained, no takedown. Hook TTS returned valid MP3. Channel SOP docs/fish-audio-tts.md and episode voice-catalog-check.json.
