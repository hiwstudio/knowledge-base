---
title: Flow video candidate counts require unique content hashes rather than distinct download names
tags: hiw, flow, video, qc, downloads
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

What: A returned HIW Flow video x2 checkpoint contained two differently named MP4 downloads but only one unique clip. Both files were 2,342,699 bytes with SHA-256 339b3060c43d06c7edb22ff1a72fb9d44937d3e785a0d9b7dc154e7b8b108630.
Why: Distinct filenames and a user report of completion do not establish two generated alternatives. Probe actual media too: this returned source was eight seconds, 1920x1080 H.264 at 24fps with AAC despite the six-second prompt package. Duration does not prove which model/settings ran.
Use when: Receiving manual Flow outputs. Hash before selecting candidates; retain originals, review the unique clip, and request the other existing result tile before spending credits on regeneration. Separate technical decode success from visual approval. Here sampled full frames showed an unrequested hand and changing smile; no trim was approved. Dense face sheets and normal-speed playback are different checks.
Evidence: HIWstudio/longform-pilots/c2-native-character-pro-x2/story-pilot-flow-video-r01/production/received-videos.json and qc-report.md. Full decode passed, 32 full-frame samples and all 192 frames represented in partial face crops; normal-speed playback was not performed. Remaining generation held, liked baseline unchanged.
