---
title: Frame-limited picture repairs need a separate mux to preserve every original audio packet
tags: ffmpeg, audio, qa, throughcut, repair
project: throughcut
agent: codex
confidence: high
created: 2026-10-17
updated: 2026-10-17
---

What: A frame-limited FFmpeg picture encode can truncate the tail of a copied AAC stream even when -c:a copy is used. A separate final mux from the complete original audio preserved every AAC packet and its duration/start time.
Why: The video frame limit can stop output before all source audio packets are consumed. A successful audio probe and a nearly identical duration are weaker than hashing the copied AAC payload and comparing stream timestamps.
Use when: A technical picture-only repair must retain an approved mix exactly. Render the picture, then map its video and the complete original audio into the final file without -shortest. Preserve the original fractional video start offset rather than assuming zero.
Evidence: Throughcut Dawkins1366 firstpicture-limited render failed AAC payload identity; the separate mux passed SHA256=2b684c631c956d04330a43e2dcdb3286849fa8049a21318541e0cf2ac2cd446b and retained692.248s audio. Original video start was0.021029s, not0; final timestamp-match mux preserved it with20766frames at30fps. See repair-2026-10-17/tools/qc_repair.py and timestamp-match-command.json.
