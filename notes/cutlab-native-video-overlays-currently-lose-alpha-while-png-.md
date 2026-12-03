---
title: CutLab native video overlays currently lose alpha while PNG checkpoints preserve editable layers
tags: cutlab, hiw, alpha, remotion, handoff
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

What: The installed CutLab ffgraph converts non-image video layers to yuv420p, dropping alpha; RGBA PNG overlays preserve it. For a bounded still-based review, timed PNG checkpoints can supply separately editable layers while retaining animated Remotion and alpha masters separately.
Why: Valid VP9 alpha metadata does not prove a native editor composite; its filter chain can discard transparency after decoding.
Use when: Importing motion graphics into CutLab. Check installed compiler and render a native preview before promising video-alpha support. Disclose checkpoint-versus-eased motion and raster-versus-native text editability.
Evidence: C:/Users/ALLTRON/content/CutLab/apps/server/cutlab/render/ffgraph.py uses format=rgba only for images and format=yuv420p for non-image video. HIW Theo pilot proj_k8c249ze r16 uses eleven PNG overlays, six plate cuts and one solo narration clip. Native full preview reviewed; no black background over Theo, -14.15 LUFS / -3.49 dBTP.
