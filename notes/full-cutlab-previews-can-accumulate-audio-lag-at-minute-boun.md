---
title: Full CutLab previews can accumulate audio lag at minute boundaries despite clean picture
tags: cutlab, audio, clock, qc, video
project: all-tron
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: A full CutLab single-master preview can have clean picture but accumulating audio lag at 60-second chunk joins; a short preview's common AAC lead is not a whole-program correction.
Why: AL-0006 measured 1024 samples initially, then +1536 samples per minute, reaching 10240 samples/213.33ms after 360s. Fixed-clock audio correlation failed despite 12495 picture frames and zero black intervals.
Use when: Validate every-second audio continuity across full native output. Use a bounded lag diagnostic to identify chunk discontinuities, never to silently certify a varying alignment. Exclude failed derived previews; preserve original editable project.
Evidence: AL-0006 cutlab-playback-native-qc.json and qa/native-preview-audio-diagnostic.json. Imported original streamed through documented media API matched authoritative 436225628 bytes and SHA-256 035b9d16a369e6d8042935f3c3476e60a8f49e1a847bfc0a21bcc7e784fd8456. Deliver checked MP4/original asset, not failed preview; no shared-engine patch made.
