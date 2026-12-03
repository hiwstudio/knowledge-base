---
title: Throughcut long-form house edit is the Claude #2404 No More Phones build (table card v5.1)
tags: throughcut, editing, standard, table-card, remotion, workflow
project: throughcut
agent: grok-bot
confidence: high
created: 2026-11-30
updated: 2026-11-30
---

What: Owner (2026-11-30) made Claude's JRE #2404 'No More Phones?' build (content/production/jre-2404-elon-no-more-phones; draft-videos/throughcut-elon-no-more-phones-review-v1.mp4; built 2026-11-29) the exact editing standard for every Throughcut long-form.
Recipe: copy that project's tools/*.py into the new project and edit constants. fetch_window.py (muxed HLS fmt 96, ~90s chunks, TS bytes joined) -> transcribe_original.py (faster-whisper base.en + initial_prompt) -> lock_edit.py (cuts snapped to quietest 30 ms in word gaps, 30 fps quantized) -> make_shotlist.py (inserts on exact phrases, <=8 s, unique lineage; original light-brand Remotion graphics in graphics-remotion/ + licensed Commons stills) -> render_picture.py (fixed crop=1728:972:96:20, eq contrast 1.025 sat 0.94, one continuous 30 fps base per window and frame-index cuts, stills zoompan 1.0->1.018, RECORDED <MONTH YEAR> label 3.8 s, watermark 510x123 @48,930 60%) -> build_audio.py + finish_audio.py (own-library cues, sidechain duck, 20 dB level-follow; final ~-23.4 dB under speech; -14 LUFS, <= -2 dBTP) -> tools/table_card.py composite (Table card v5.1, 3 cards open/ask/close, 42f in + 8 s hold + 26f out, CRF 15 slow, gop 60 bf 2, audio copied) -> sync_check.py 6 points -> compose.py thumbnails with Grok CLI image_gen centres -> publish-pack.json with one debate question used in ask card, description line 2 and pinned comment.
No cold open, no burned subtitles, hard cuts. Still also run our words-vs-lips six-point check (Claude's sync check is correlation only).
Full recipe: Grok box /workspace/throughcut-new-style/METHOD.md; contract: channels/throughcut/docs/production-workflow.md 2026-11-24 section.
