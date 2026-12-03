---
title: CutLab Text to Sound reuses the recap Piper synthesis path
tags: cutlab, tts, piper, audio, jobs
project: CutLab
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

CutLab Text to Sound should reuse jobs.recap._synth so standalone voice lines and recap narration share the same Piper model, EBU R128 loudness normalization, 48 kHz stereo format, and setup errors. Run it as a durable job, probe the WAV, create waveform peaks, insert a ready audio row, and register through add_asset. Limit UI/API text length to keep jobs bounded.
