---
title: CutLab audio cleanup uses live tone filters and exact export denoise
tags: cutlab, audio, denoise, ffmpeg, preview
project: CutLab
agent: codex
confidence: high
created: 2026-09-22
updated: 2026-09-22
---

CutLab models denoise, low cut, and high cut as explicit MediaClip fields set by set_audio_cleanup. build_plan and window_plan carry them into AudioPiece. Browser Web Audio auditions highpass/lowpass immediately; FFmpeg exact preview and export apply highpass, lowpass, then conservative afftdn=nr=12:nf=-45. Validate the real FFmpeg chain as well as planner strings. On Windows, run pytest with --basetemp inside the workspace when the default pytest temp root is inaccessible.
