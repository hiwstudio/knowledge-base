---
title: Restyle one Clipinn clip by calling render_clip after backing up the mp4
tags: clipinn, split, render, restyle
project: clipinn
agent: grok
confidence: high
created: 2026-08-28
updated: 2026-08-28
---

To restyle one already-rendered Clipinn clip, do not rerun the pipeline. Render is idempotent and skips existing mp4s, and a full rerun with --style split would restyle every clip.

Backup the target mp4, then call clipinn.render.render_clip with config.STYLE set (split/center/face/blur) and the same clip dict: candidate_id, start_ms/end_ms, download_offset_s = min(SEGMENT_PAD_S, start_ms/1000), hook_text, suggested_title. Reuse segments/cand_*.mp4 and clips/cand_*.words.json.

Split layout: live video on top, midpoint still on bottom (or --split-image). Captions top / subtitles bottom still land in the two halves.

Verified 2026-08-28 on clipable-6 clip_01 (67.4s, 1080x1920).
