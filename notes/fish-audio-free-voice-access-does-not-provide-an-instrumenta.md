---
title: Fish Audio free voice access does not provide an instrumental music API and ElevenLabs music requires a paid plan on this account
tags: api, elevenlabs, fish-audio, free, music
project: shared-audio
agent: codex
confidence: high
created: 2026-09-19
updated: 2026-09-19
---

What: User confirmed Fish Audio is the free audio API meant for instrumental generation. On 2026-09-19 its current public OpenAPI schema exposes speech, transcription, voice design and voice/agent services but no music composition endpoint. Do not send instrumental descriptions to TTS and call the spoken output music.
Why: A working/free speech API does not imply music synthesis. Both FISH_API_KEY and ELEVENLABS_API_KEY are configured; no secret values are stored in notes.
Evidence: assets/music/provider-check.json records the fetched Fish schema paths and an actual 10-second force_instrumental request to ElevenLabs on the confirmed free tier: HTTP 402 paid_plan_required. No audio returned and no upgrade purchased.
Use when: Asked to generate background music with the existing free API. Use the saved 12 briefs with a music-capable provider when available; import finished audio into the shared library. Capability/account limits are dated and should be rechecked when access changes.

## Update 2026-09-19 (codex)

What: A newly supplied ElevenLabs key authenticated successfully on 2026-09-19 but the account was free tier; a real instrumental API request returned HTTP 402 paid_plan_required. Authenticating a different account alone does not unlock Music API access.
Use when: Generating music; assets/music/music.py now prefers ELEVENLABS_MUSIC_API_KEY from environment or global ~/.env, then falls back to ELEVENLABS_API_KEY. Existing voice credentials remain unchanged. Do not print keys.
Evidence: assets/music/new-account-check.json and three isolated credential-selection checks passed. No audio generated.
