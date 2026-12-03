---
title: CutLab audio effect presets share revisioned exact-render settings
tags: cutlab, audio, effects, ffmpeg, preview
project: CutLab
agent: codex
confidence: high
created: 2026-09-22
updated: 2026-09-22
---

CutLab audio effects are explicit MediaClip presets set by set_audio_effect and carried by AudioPiece through full and windowed render plans. Voice Enhance uses highpass, a 3 kHz equalizer boost, and compression; Telephone uses 300-3400 Hz band limiting; Echo uses aecho. Browser Web Audio approximates Voice Enhance and Telephone immediately, while exact segment preview/export is authoritative for every preset and the Echo tail. Test each filter chain with real FFmpeg, not only string assertions.
