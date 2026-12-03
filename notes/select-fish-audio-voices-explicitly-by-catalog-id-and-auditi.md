---
title: Select Fish Audio voices explicitly by catalog ID and audition expression settings
tags: all-tron, fish-audio, voiceover, tts
project: all-tron
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: For All Tron Fish narration, explicitly choose an English/American catalog voice and pass its live `_id` as `reference_id`; a successful TTS request alone does not confirm the intended voice identity.
Why: Fish voice-list entries expose `_id`, while synthesis selects via `reference_id`; recording the exact ID, license flag, and settings makes auditions reproducible. Temperature controls expressiveness, so compare modestly higher values on the same excerpt.
Use when: Creating or debugging All Tron narration in Fish Audio; verify the live catalog, never assume its default voice, and keep `licensed=false` voices private until rights are confirmed.
Evidence: On 2026-09-30, `Alex-young Male American` (`855c6a08b30b43e29ec0f91b8f94d9f5`) synthesized successfully with `s2.1-pro-free`, `temperature=0.82`, `top_p=0.7`; output validated as mono 44.1 kHz MP3. Official Fish TTS docs document `reference_id` and temperature behavior.
