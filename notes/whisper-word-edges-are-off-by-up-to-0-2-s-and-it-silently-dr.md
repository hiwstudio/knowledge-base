---
title: Whisper word edges are off by up to 0.2 s and it silently drops words, so verify a word-cut edit by transcribing the assembled cut
tags: whisper, editing, talking-head, captions, ffmpeg, qa
project: smart-system-guy
agent: claude-code
confidence: high
created: 2026-12-01
updated: 2026-12-01
---

What: When cutting a talk from faster-whisper word timestamps, (1) select words by START time inside a keep range, never by end time (an end-time test silently dropped the last word of 11 ranges, e.g. the hook's "system"); (2) snap every cut to the quietest 10 ms frame near the nominal edge, bounded by the middles of the neighbouring words; (3) frame-align cut points (round to 1/30 s) so video and audio pieces have equal lengths and captions don't drift across 60+ joins; (4) assemble an audio-only preview from the source WAVs with numpy in seconds, transcribe it, and READ it before the 25-min video cut.
Why: Whisper missed "my audio" entirely ("websites to make I don't need" was really "to make my audio, I don't need"), so a filler drop broke a sentence; dropping a "like" next to "feels" smudged it; starting "that's" at whisper's edge made it "as". Only re-transcribing the cut exposed these. A per-join tester (transcribe the source window at 3 candidate starts) settles each bad join in a minute; record the winner as a START_AT override.
Captions: take caption words from the transcript of the assembled cut, not the source transcript; they match what is heard and keep sentence-end punctuation for caption group breaks. Apply phrase fixes ("chat jbt" -> ChatGPT, "a4" -> MP4).
Evidence: Smartsystemguy drafts/video-01-first-talk/work (build_edit.py, audio_preview.py, join_test.py, plan_v2.py), v2 2026-12-01.
