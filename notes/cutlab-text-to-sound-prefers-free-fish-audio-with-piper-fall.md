---
title: CutLab Text to Sound prefers free Fish Audio with Piper fallback
tags: cutlab, tts, fish-audio, piper, audio
project: CutLab
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

CutLab Text to Sound prefers Fish Audio s2.1-pro-free when FISH_API_KEY is loaded from apps/server/.env or the machine-wide ~/.env. The free model must not send reference_id; custom voices are paid-tier. Adapt the recap engine request shape, retry 429/5xx/network failures, normalize returned WAV to -16 LUFS at 48 kHz stereo, and record the actual provider in durable job artifacts. Fall back to Piper so quota or outages do not block editing.
