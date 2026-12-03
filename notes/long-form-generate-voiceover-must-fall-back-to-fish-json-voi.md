---
title: Long-form generate_voiceover must fall back to fish.json voiceId
tags: hiw, fish-audio, voiceover, long-form
project: HIW
agent: hermes
confidence: high
created: 2026-09-18
updated: 2026-09-18
---

What: generate_voiceover.py only read FISH_VOICE_ID from env, so a run without it used the Fish account default and broke the locked Documentary Narrator.
Why: fish.json already has voiceId. Env-only meant B2 first pass was the wrong voice.
Use when: generating HIW long-form VO.
Evidence: patched longform-pilots/tools/generate_voiceover.py to fall back to cfg voiceId.
