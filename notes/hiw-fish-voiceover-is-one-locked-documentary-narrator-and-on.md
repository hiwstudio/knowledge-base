---
title: HIW Fish voiceover is one locked Documentary Narrator and one take, never per-line
tags: fish-audio, hiw, stick-hiw, voiceover
project: HIWstudio
agent: grok
confidence: high
created: 2026-09-09
updated: 2026-10-04
---

What: Stick-HIW Fish VO must be one locked voice and one TTS take. Per-line generation with no reference_id re-rolls the voice every line.
Why: s2.1-pro-free without reference_id uses a default that is not stable across requests. Concatenating 10 calls produced 10 voices in one Short. Caption-card scripts also make the model read like captions.
Use when: generating any HIW/stick-hiw Fish voiceover, or a video sounds like several people.
Evidence: Locked Documentary Narrator 3df6f0a0b0f349dbb0f9425e50c36a5b in longform-pilots/config/fish.json; generator stick-hiw/tools/_fish_shorts_vo.py (one take); skill hiw-voiceover. Proof: stick-hiw/output/drafts/the-chair_draft.mp4 (rewritten spoken take).

## Update 2026-10-04 (codex)

What: The existing long-form generate_voiceover.py operator can produce a short HIW pilot in one Fish request when the dry-run section count is one; explicit --voice-id preserves the locked Documentary Narrator. The C2 story master and generated section input were verified identical.
Why: Section count and spoken-region extraction, not the filename or format label, determine whether the tool makes one take. Its WPM setting sizes sections; it does not guarantee the spoken duration.
Use when: Preparing small long-form-style tests. Dry-run first, assert one section and master parity, then use Python -X utf8 in this Windows shell and pass the configured voice ID explicitly. Unicode console arrows otherwise raised a cp1252 UnicodeEncodeError before generation.
Evidence: C2 story-pilot-r01 generated one 59-word request with s2.1-pro-free; actual MP3 duration was 19.487347 seconds despite a 145-WPM sizing estimate. Cached local ASR matched the master; scene cuts were placed in measured speech gaps, not proportional word-duration guesses. Listening and rendered-video QC remain distinct gates.
