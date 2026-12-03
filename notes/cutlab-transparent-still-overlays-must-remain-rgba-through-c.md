---
title: CutLab transparent still overlays must remain RGBA through compositing
tags: cutlab, draw, overlay, alpha, ffmpeg
project: CutLab
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

Transparent drawing, sticker, and cutout PNG clips must remain RGBA through `_piece_video_chain`. Converting still-image pieces to yuv420p before the overlay filter destroys alpha and produces an opaque black rectangle. Use `format=rgba` for `piece.is_image`; only add an RGBA conversion for non-image clips when applying opacity. Verify with an exact render over visible source footage, not only graph-string assertions.
