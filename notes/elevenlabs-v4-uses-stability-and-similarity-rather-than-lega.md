---
title: ElevenLabs v4 uses stability and similarity rather than legacy style and speed controls
tags: elevenlabs, v4, voiceover, api
project: all-tron
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-10-14
---

What: On2026-10-14 official ElevenLabs docs and live catalogs confirmed eleven_v4. Successful Liam auditions/full TTS used only stability0.5 and similarity_boost0.75; legacy style/speed/speaker-boost settings were not copied.
Why: Recovered reference settings identify a past model, not the newest API or its accepted controls. The broad models overview emphasized dialogue, while current quickstart/product docs and actual Create speech calls supported single-voice v4.
Use when: Moving a historical ElevenLabs narration preset to a newer model. Recheck live catalog/current primary docs, compare a short same-text take, and keep full generation receipts. Latest does not establish subjective preference.
Evidence: AL-0007 hook-v4-generation.json and full-v4-generation.json returned200; model_id eleven_v4, one continuous full7294character take. Official docs https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech and https://elevenlabs.io/docs/eleven-api/quickstart . No credentials in notes.
