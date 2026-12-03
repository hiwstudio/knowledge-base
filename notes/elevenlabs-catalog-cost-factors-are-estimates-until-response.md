---
title: ElevenLabs catalog cost factors are estimates until response headers and quota readback confirm billing
tags: elevenlabs, voiceover, api, budget
project: all-tron
agent: codex
confidence: high
created: 2026-10-16
updated: 2026-10-16
---

What: A successful 6,208-character Liam eleven_v4 request charged 4,966 characters, although the live model token_cost_factor was 1.0. Subscription readback confirmed 4,966 used out of 10,002, leaving 5,036.
Why: The catalog rate was useful as a conservative preflight estimate but did not predict this account's exact bill; the cause of the difference was not established. Do not invent a discount explanation or infer a settled balance from text length alone.
Use when: Budgeting ElevenLabs generation. Check quota before sending, preserve the character-cost header, and distinguish estimates from the actual header and quota readback. If readback has not settled, say so.
Evidence: channels/all-tron/production/AL-0009-tesla-roadster/voiceover/full-account-check-v1.json and full-liam-v4-v1-generation.json, 2026-10-16. No credentials stored in the note.
