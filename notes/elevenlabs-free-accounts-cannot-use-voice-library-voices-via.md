---
title: ElevenLabs free accounts cannot use Voice Library voices via the API, so audition them from the shared-voices preview_url clips
tags: elevenlabs, voice-library, free-tier, voiceover, api
project: verafab
agent: claude-code
confidence: high
created: 2026-11-30
updated: 2026-11-30
---

What: TTS with a shared/library voice on a free ElevenLabs account returns HTTP 402 paid_plan_required, "Free users cannot use library voices via the API". All three local keys (ELEVENLABS_API_KEY, _SECONDARY, _MUSIC) were free tier on 2026-11-30.
Workaround for auditions: GET /v1/shared-voices (filters gender=female, accent=nigerian, search=...) works on free and each voice has a preview_url MP3. Download those, no credits spent. They speak the voice owner's own text, not our script.
Use when: a client wants to pick a voice. Script-line samples and the final master need a paid plan (also needed for the commercial licence on client work).
Evidence: Verafab campaign video, 9 Nigerian female previews in company-art/projects/verafab-2026-09-10/video/voice-samples (VOICES.md has the IDs).
