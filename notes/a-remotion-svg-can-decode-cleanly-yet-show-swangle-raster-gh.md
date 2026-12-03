---
title: A Remotion SVG can decode cleanly yet show swangle raster ghost strips that disappear with ANGLE
tags: remotion, render, windows, qc, video
project: all-tron
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-10-14
---

What: A thermal SVG rendered duplicated diagram/background strips with swangle in both PNG and encoded video despite successful decode.
Why: Raster/compositor failure is not a codec error; exact underlying cause is not proven.
Use when: A clean static layout produces ghost strips; compare identical composition and props under ANGLE, preserve revisions, inspect actual encoded replacements.
Evidence: All Tron AL-0007 thermal-v4 encoded5s check is corrupted; ANGLE frame190 and thermal-v5 encoded5s check are clean. Final delivery uses v5 and passes sampled picture plus full decode.
