---
title: CutLab extracted audio is a durable M4A derivative asset
tags: cutlab, audio, extract, ffmpeg, jobs
project: CutLab
agent: codex
confidence: high
created: 2026-09-22
updated: 2026-09-22
---

CutLab extracts video audio as a durable derivative job: validate the source has audio, map 0:a:0, encode 192 kbps AAC into M4A with faststart, probe the result, generate waveform peaks, insert a ready audio row, then register it through add_asset. A full-length source test is valuable because it exercises lease duration, encoding, waveform generation, and EDL registration rather than only endpoint acceptance.
