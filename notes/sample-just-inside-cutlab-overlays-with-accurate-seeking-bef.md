---
title: Sample just inside CutLab overlays with accurate seeking before diagnosing black frames
tags: cutlab, ffmpeg, qa, throughcut
project: Throughcut
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: When a CutLab overlay looks black in one extracted frame, recheck the full render with accurate post-input seeking just inside the overlay.
Why: A fast pre-input seek at the exact enable boundary can produce a misleading still; it does not by itself prove the rendered timeline is missing the overlay.
Use when: A full MP4 frame grab disagrees with a CutLab segment preview or the expected overlay, especially at a cutaway start.
Evidence: Goggins r20 samples at 25.2s, 303.2s, and 664.2s showed all three inserts, while the earlier fast seeks at exact boundaries appeared black; the channel draft hash matches the CutLab master.
