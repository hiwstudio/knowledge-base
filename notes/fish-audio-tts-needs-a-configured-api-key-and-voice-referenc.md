---
title: Fish Audio TTS needs a configured API key and voice reference for All Tron MixFix
tags: all-tron, dotenv, fish-audio, mixfix, operator-mode, tts
project: mixfix-engine
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

Fish Audio's hosted TTS API uses a bearer API key and a voice model reference ID for a specific voice. The All Tron AL-0003 MixFix project has no Fish Audio adapter or configured FISH_API_KEY/voice reference, so do not silently fall back to another provider or overwrite voice.mp3; request secure local credential setup and the intended Fish voice ID first.

## Update 2026-09-29 (codex)

On this machine, Fish Audio credentials are stored in C:\Users\ALLTRON\.env, not exported into the Windows/Codex process environment. The Recap Engine's config.py loads its project .env and then the global user .env via python-dotenv; use that loader before concluding Fish is unavailable, and never print the key. Voice models are discoverable with the authenticated GET /model endpoint and selected by reference_id. Current Fish TTS docs list s2.1-pro-free and accept reference_id for single-speaker synthesis; a short request confirmed this setup works. Some local Recap Engine comments claiming reference IDs require paid models are stale; re-check current Fish docs/API before relying on them.

## Update 2026-09-29 (codex)

What: Fish Audio TTS is configured and works for All Tron MixFix; a Liam synthesis produced a 345.839-second 44.1 kHz mono track using model s2.1-pro-free and voice reference 30c0f62e3e6d45d88387d1b8f84e1685. The note’s opening claim that this project has no configured key/adapter is superseded and false for this machine.
Why: The Fish key is in C:\Users\ALLTRON\.env and is loaded by the Recap/MixFix dotenv configuration path; checking only the Windows or Codex process environment gives a false negative. Never print the key.
Use when: For All Tron voice work, follow channels/all-tron/docs/fish-audio-tts.md, load the established dotenv config, discover/select a voice by reference_id, and persist a new version without overwriting the user’s original voice.mp3. Confirm commercial-use rights before publication; this Liam catalog entry was marked licensed=false.
Evidence: Authenticated GET /model and text-to-speech both succeeded in the 2026-09-29 AL-0003 run; measured output duration 345.839 s. Fish API references: https://docs.fish.audio/api-reference/endpoint/openapi-v1/text-to-speech and https://docs.fish.audio/api-reference/endpoint/model/list-models.
