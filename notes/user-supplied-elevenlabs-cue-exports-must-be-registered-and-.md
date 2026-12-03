---
title: User-supplied ElevenLabs cue exports must be registered and auditioned before automatic music selection
tags: music, elevenlabs, review, loop, workflow
project: shared-audio
agent: codex
confidence: high
created: 2026-09-20
updated: 2026-09-20
---

What: Ten user-supplied ElevenLabs Music exports were imported into C:\Users\ALLTRON\assets\music and mapped to controlled-pressure, curious-mechanism, hidden-thread, competitive-drive, human-oddity, precision-garage, forward-motion, the-stakes-emerge, quiet-weight and a-way-forward.
Why: music.py import-cue hashes and measures each file and stores the cue roles, provenance and intended metadata. Because no listening pass was supplied, all ten remain needs_review and are excluded from automatic find/plan selection.
Use when: A user drops generated audio files and expects the shared production system to use them. Register first, then attach review JSON with actual no-vocals check, measured BPM/key if known, and an auditioned loop region before marking ready.
Evidence: music.py scan reports 34 registered tracks, 10 generated cue tracks, 0 ready and 10 needs_review; measured durations 60.03–210.05 seconds.
