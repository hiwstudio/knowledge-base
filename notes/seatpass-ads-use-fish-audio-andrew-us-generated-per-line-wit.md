---
title: SeatPass ads use Fish Audio Andrew US, generated per line with designed silence, not a one-shot take
tags: ads, fish-audio, seatpass, voiceover
project: seatpass
agent: grok
confidence: high
created: 2026-08-14
updated: 2026-08-14
---

What: SeatPass commercials use Fish Audio, not ElevenLabs. Voice is the public Andrew US storytelling/deep model (d67524ad1936410896ad120583cb1117), s2.1-pro-free. Generate each VO line separately and concat with designed silences ? a one-shot 42-word take came out at 14s, too tight for the freeze and CTA hold.

Why: The account has FISH_API_KEY (global + HIW longform-pilots/.env). ElevenLabs Andrew is not on the stock roster. Fish's Andrew Tate clones exist in search results and must be skipped.

Use when: generating SeatPass / Access Club voiceover.

Evidence: production/audio/vo.mp3 19.50s; production/scripts/gen_fish_vo.py; HIW tools/fish_tts.py.

## Update 2026-08-14 (grok)

What: SeatPass ad VO must use an advertisement-tagged Fish voice and say the prices. Andrew US storytelling/deep is an audiobook voice ? it will never feel like a spot. Working pick: Larrry (Advertising) d114dfc1ac7f422d88faf45da0f937e3. Backups: Steve Scott, Vox. Skip Smash/Tate/EA Sports/radio DJs.

Why: Fish tags tell you the training. Narration+documentary reads essays. Advertisement+announcer+promotional punches numbers. Emotion markers ([surprised] on the price, [frustrated] on the question, [determined] on the CTA) are part of the ad, not decoration.

Use when: generating or recasting SeatPass / Access Club commercials.

Evidence: production/voice-research.md; auditions in production/audio/auditions/; vo.mp3 16.35s.
