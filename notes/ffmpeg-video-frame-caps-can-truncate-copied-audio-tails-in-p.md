---
title: FFmpeg video frame caps can truncate copied audio tails in picture-only calibration muxes
tags: ffmpeg, audio, hiw, qc, calibration
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: In Good Mug calibration, a final mux with -frames:v 768, -t 32 and copied AAC produced all video frames but only 2,914,304 decoded mono s16 audio bytes instead of the baseline 3,072,000. Removing the final video-frame cap while retaining the finite picture and -t 32 produced 768 frames and byte-identical decoded audio.
Why: A video frame-count termination can end mux processing before the copied audio tail is drained in this installed FFmpeg 4.2.3 workflow. This was caught by output PCM identity, not programme duration alone.
Use when: Making picture-only timing variants that must preserve an approved soundtrack; check both frame count and decoded audio coverage/hash. Do not infer that every frame-capped mux or FFmpeg version behaves identically.
Evidence: C:/Users/ALLTRON/HIWstudio/longform-pilots/d1-the-good-mug/production/calibration-r01/findings.md ; calibration-r01/timing-comparison-receipt.json, 2026-10-09. Corrected decoded audio SHA256 c8cd347b2e3899ea4a1adbe30a3a3c14369d5f9d307773b79094f847486cf010.
Limits: Retained failed artifact for diagnosis; this failure shortened the tail and does not itself demonstrate missing speech. Audio identity preserves prior content checks, not subjective listening approval.
