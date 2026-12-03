---
title: A CutLab section download must validate coverage of both streams before editing
tags: cutlab, youtube, segments, audio, throughcut
project: throughcut
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: A section download can cover the requested video interval while its audio stream ends much earlier.
Why: Section-based muxing or fragment timing can leave video and audio with different coverage, so clip duration alone is not sufficient validation.
Use when: Fetch padded short chunks with live Firefox cookies, trim handles with MixFix, verify both streams in every chunk, then verify the joined selected window before importing it into CutLab.
Evidence: One 975-second JRE range export had about 975 seconds of video but only about 137 seconds of audio; 22 short chunks passed per-stream coverage checks and joined to a complete selected window.
