---
title: Record ElevenLabs settings because the Revuelto reference has no generation manifest
tags: all-tron, elevenlabs, metadata, quota, voiceover
project: all-tron
agent: codex
confidence: high
created: 2026-10-01
updated: 2026-10-01
---

The AL-0002 Revuelto reference preserves the final narration script and audio but does not preserve its ElevenLabs voice ID, model, or generation settings. Do not claim exact preset reproduction from the audio alone; capture provider, voice ID/name, model, settings, and script hash on every future narration. Before generation, confirm live provider quota through an authenticated API/account path. In this Codex session there was no ElevenLabs connector, environment key, local channel .env, or signed-in ElevenLabs browser session, so neither quota nor synthesis could be verified.

## Update 2026-10-01 (codex)

What: The user's general `C:\Users\ALLTRON\.env` holds `ELEVENLABS_API_KEY`; Codex may not inherit it, so load only that variable into process memory when needed.
Why: `GET /v1/user/subscription` with `xi-api-key` provides the live character count/limit and overage cap; do not infer account quota from memory. The history API can recover generation metadata when the project lacks a manifest.
Use when: All Tron requests ElevenLabs TTS; check live quota before generation, respect the owner's threshold, and text-match history items to the canonical script before treating their voice settings as the reference. Never print or store the key.
Evidence: On 2026-10-01, one history item matched the first 4,734 normalized characters of AL-0002's canonical script and returned the Liam voice ID/model/settings; a second chunk was not verified.

## Update 2026-10-01 (codex)

All Tron has two distinct ElevenLabs API credentials in C:\Users\ALLTRON\.env: ELEVENLABS_API_KEY and the owner-provided ELEVENLABS_API_KEY_SECONDARY. The primary account can be below the production threshold while the secondary account has its own quota. Query GET /v1/user/subscription separately per authorized key; never print or persist key values. For AL-0003, the primary had 2,821 characters remaining and was not used. The secondary had 8,650 remaining; one 5,532-character script generation succeeded and left 3,118. The actual MP3 was saved and verified at 341.658 seconds; retain provider original and create a separate level-matched handoff. Record only variable name, voice/model/settings, quota before/after, script hash, and output measurements.
