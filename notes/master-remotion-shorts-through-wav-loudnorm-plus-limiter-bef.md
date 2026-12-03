---
title: Master Remotion shorts through WAV loudnorm plus limiter before AAC or true peak will miss -1 dBTP
tags: remotion, audio, loudness, ffmpeg, systemlab
project: systemlab-shorts
agent: grok
confidence: high
created: 2026-08-23
updated: 2026-08-23
---

What: On this machine's ffmpeg 4.2, loudnorm piped straight into AAC leaves true peak above -1 dBTP (measured -0.4 to 0.0). The pass that works is: extract PCM WAV -> loudnorm I=-14 TP=-1.5 -> alimiter level=false limit=0.84 -> remux AAC 192k.
Why: AAC encoding reconstructs inter-sample peaks the limiter never saw in the compressed path. WAV gives the limiter a real waveform; a ~1.5 dB pad then survives the encode.
Use when: mastering SystemLab (or any Remotion) shorts to the -14 LUFS / -1 dBTP gate after a render that includes short SFX clicks.
Evidence: SL-0001 2026-08-18. Direct loudnorm-to-AAC failed true_peak; WAV path passed at -14.2 LUFS / -1.4 dBTP (out/sl0001-qa-report.json).
