---
title: CutLab preview audio must await AudioContext resume before playing media elements
tags: cutlab, audio, preview, webaudio, qa
project: CutLab
agent: codex
confidence: high
created: 2026-09-19
updated: 2026-09-19
---

The CutLab live preview audio race was caused by checking AudioContext.state synchronously after the play click. React mounted the AudioLayer while the context was still suspended, so the effect paused the element and never retried when resume completed. Waiting on context.resume() before audio.play(), requesting resume in the connection effect, and setting crossOrigin before src makes browser review playback audible; verify with AudioContext running and an advancing, unpaused audio element.
