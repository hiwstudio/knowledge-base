---
title: ElevenLabs v3 performance-tag alignment can hide the real first spoken word
tags: elevenlabs, voiceover, audio, timing, seatpass, bugfix
project: seatpass
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-06
---

What: In the SeatPass Laura eleven_v3 /with-timestamps takes, alignment assigned the nonspoken [smiling] tag 0–0.448s even though substantial spoken audio started around0.04s. Trimming at the first filtered lexical word minus55ms cut off Austin and G.
Why: Character/tag alignment is not a reliable acoustic silence detector. Green lost0.409s and30.93%of first-phrase energy; blue lost0.449s and10.80%. Cached local ASR recognized Austin/G in originals and and/E in old mixes. Peak/clipping checks alone could not expose intelligibility loss.
Use when: Editing an expressive TTS take. Preserve the first phrase from source sample0, add a deliberate timeline pre-roll, and establish its caption/word clock using local ASR and waveform evidence. Keep midpoint-bounded handles for later phrase cuts, but do not apply that rule blindly to the beginning or performance tags. No new voice generation is required when the original is intact.
Evidence: production/audio-opening-fix-2026-10-06; both jobs/audio/opening-audit-v1.json and opening-restoration-v2.json. Source beginning restored with450ms pre-roll; voice PCM after4s remains byte-identical. External ASR upload was rejected by auto-review, so the installed cached faster-whisper-small.en model handled diagnosis without uploading files.
