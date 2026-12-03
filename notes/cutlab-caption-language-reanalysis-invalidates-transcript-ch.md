---
title: CutLab caption language reanalysis invalidates transcript checkpoints
tags: cutlab, captions, whisper, language, assets
project: CutLab
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

CutLab caption language is a transcription input, so the Media Analyze control passes an optional ISO language to faster-whisper. Explicit-language reanalysis must invalidate transcript, saliency, and final understanding checkpoints or the durable worker will reuse the prior transcript. Caption generation then exposes max_words and cap_style through the existing caption_from_transcript op. Every generated/extracted audio derivative must persist ffprobe raw JSON; otherwise understanding assumes has_audio=false and skips Whisper.
