---
title: Multi-clip ranked Short segments frame subclips before compositing static overlay
tags: all-tron, shorts, ranking, ffmpeg, remotion, multi-clip
project: all-tron
agent: gemini
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

What: When a rank segment in a 9:16 vertical Short consists of multiple user-selected moments (subclips), frame each subclip independently in 21/58/21 (blurred top/bottom, sharp center) with 0.04s click-prevention audio fades, concatenate the framed subclips via ffmpeg concat demuxer, and composite the single transparent Remotion PNG overlay over the concatenated video.
Why: Compositing the overlay on individual subclips before concatenation can cause micro-stutters or visual flicker at cut boundaries. Compositing the overlay once over the concatenated rank segment guarantees 100% rock-solid, flicker-free graphics while allowing sharp cuts in the footage.
Use when: Assembling multi-clip rankings in All-Tron or WAW using Remotion transparent overlays.
Evidence: Successfully applied on ALL TRON RANKED 002 (Top 7 NA V12 Screams) across multi-clip ranks (Ranks 4, 3, 2, and 1).
