---
title: CutLab audio fades preserve clip-boundary timing in full and windowed renders
tags: cutlab, audio, fade, render, preview
project: CutLab
agent: codex
confidence: high
created: 2026-09-21
updated: 2026-09-21
---

Audio fades are timeline-duration properties of MediaClip and must flow into AudioPiece for both full renders and windowed segment previews. Window plans preserve a fade only in the chunk containing its original clip boundary.
