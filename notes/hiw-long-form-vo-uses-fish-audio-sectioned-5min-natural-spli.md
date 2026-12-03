---
title: HIW long-form VO uses Fish Audio sectioned ~5min natural splits not one-shot TTS
tags: hiw, fish-audio, voiceover, long-form, operator
project: human-is-weird
agent: grok
confidence: high
created: 2026-08-08
updated: 2026-08-08
---

Fish Audio TTS for longform-pilots: tools/generate_voiceover.py splits script.md at beat/paragraph boundaries (~5 min / 145 wpm), generates section_XX.mp3 via api.fish.audio/v1/tts, ffmpeg-concats to voiceover.mp3. Key only in longform-pilots/.env as FISH_API_KEY (gitignored). Not wired into Remotion engine.
