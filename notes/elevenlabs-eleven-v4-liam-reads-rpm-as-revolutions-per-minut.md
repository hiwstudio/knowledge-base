---
title: ElevenLabs eleven_v4 Liam reads rpm as revolutions per minute while Fish Alex says R-P-M, so write R P M for ElevenLabs car scripts
tags: all-tron, elevenlabs, fish-audio, pronunciation, tts
project: all-tron
agent: claude-code
confidence: medium
created: 2026-11-29
updated: 2026-11-30
---

What: Same AL-0010 cold-open text (1,626 chars) on Fish s2.1-pro-free Alex and ElevenLabs eleven_v4 Liam (stability 0.5, similarity 0.75). Local faster-whisper ASR of Liam's take shows "ten thousand revolutions per minute" both times the text said "ten thousand rpm"; Fish's take kept "rpm". Liam: 99.5 s, Fish: 89.9 s.
Why: an expanded unit on every spec line makes a car narration wordy and longer (AL-0010's script has 18 "rpm").
Use when: synthesizing car or engine narration on ElevenLabs. Write "R P M" (or test the spelling in a short sample first). Check other units the same way (bhp, PS, kW) with an ASR diff against the text.

## Update 2026-11-30 (claude-code)

What: "rpm" in the text made eleven_v4 Liam say "revolutions per minute" (2026-11-29). Writing "R P M" fixed it for all 8 premade voices tested on 2026-11-30 (Liam, Eric, Brian, Roger, Adam, Bill, George, Daniel), confirmed by local ASR. Fish s2.1-pro-free Alex says "R-P-M" from plain "rpm".
Also: free-tier ElevenLabs API keys cannot synthesize with Voice Library (shared) voices: adding them to My Voices succeeds, but TTS returns HTTP 402 paid_plan_required. Only premade voices work on free keys.
Use when: synthesizing car narration on ElevenLabs, or planning a voice audition on free audition accounts.
