---
title: Autonomous long-form explainer pipeline uses paragraph TTS and scene-bounded Remotion chunks
tags: all-tron, mastering, remotion, tts, video, workflow
project: all-tron
agent: gemini
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: Autonomous long-form All Tron explainer production succeeds through a five-stage local pipeline: (1) paragraph-chunked Fish Audio synthesis (s2.1-pro-free, Alex-young American voice) concatenated via FFmpeg into a continuous voiceover MP3; (2) faster-whisper (small.en) CPU int8 transcription producing word-level timing maps, captions.json, and exact scene cut points; (3) scene-aligned Remotion chunking (~40-60s per chunk) rendered with --concurrency=1 --gl=angle to eliminate 16GB RAM swap thrashing; (4) stream-copy video concatenation; and (5) FFmpeg loudness mastering (-14 LUFS, -1.5 dBTP) with ducked background cues from the shared music library.
Why: Full 6-minute Remotion renders on CPU with 16GB RAM freeze or crash if rendered in a single pass or with unconstrained concurrency, while single-request TTS on 6,000-character scripts risks network timeouts. Pre-chunking both audio and video guarantees deterministic resumability and verified frame counts at every boundary.
Use when: Producing or automating full-length documentary explainers on All Tron or other long-form channels.
Evidence: AL-0005 (Mercedes Killed The AMG V8) 368.3s 14-scene production executed end-to-end with verified chunks, 915-word transcript, -14 LUFS audio, and playable preview masters.

## Update 2026-10-09 (codex)

What: Owner rejected AL-0005's graphics-only long-form draft on 2026-10-09. Technical render completion was not editorial success. The earlier note's success claim is superseded for All Tron.
Why: This channel's approved explainer language needs sourced moving clips as its spine, with authentic reference images and short diagrams supporting specific spoken mechanisms. Paragraph TTS and scene-bounded Remotion remain useful tools, not a complete visual treatment.
Use when: Rebuilding or planning All Tron long-form explainers; explicitly measure the footage/diagram split before rendering and preserve rejected versions as historical rather than calling them approved finals.
Evidence: Owner's explicit rejection; channels/all-tron/docs/decisions.md 2026-10-09; AL-0005/rebuild-v2/shotlist.json has 71.6% real moving footage, 17.0% official references, 10.3% short diagrams and 1.1% reference-conditioned illustration.
