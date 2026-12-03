---
title: Zero-drift cumulative frame rounding and Pillow multiline/glyph guards for long-form shot assembly
tags: hiw, ffmpeg, pillow, video, shotlist
project: human-is-weird
agent: gemini
confidence: high
created: 2026-11-02
updated: 2026-11-02
---

When assembling a multi-shot long-form video from a timed shotlist in Python/FFmpeg:
1. Compute cumulative frame boundaries (end_frame = round(end_sec * fps), shot_frames = end_frame - prev_end_frame) rather than rounding each shot's duration independently, preventing sub-frame drift from accumulating over 60+ shots.
2. In Pillow (PIL.ImageDraw), draw.text(..., anchor='mm') raises ValueError: anchor not supported for multiline text whenever a string contains \n; measure with draw.multiline_textbbox and call draw.multiline_text instead.
3. Windows segoeuib.ttf lacks glyphs for ?, ?, and ? (rendering tofu boxes []); use ASCII badges ([YES], [NO], [NONE]) or vector strokes on Pillow data cards.
