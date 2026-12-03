---
title: The ten new ElevenLabs cues are the only active music set and previous tracks live under archive legacy
tags: music, archive, active-set, workflow, elevenlabs
project: shared-audio
agent: codex
confidence: high
created: 2026-09-20
updated: 2026-09-20
---

What: On 2026-09-20 the shared music library was narrowed to an explicit active set named ten-new-elevenlabs-cues. The ten new cue exports have active=true; the previous 24 stock tracks were moved to assets/music/archive/legacy and marked status=archived, active=false.
Why: Keeping archived files in mood folders let ordinary search treat them as usable. Moving them and teaching music.py to exclude archived records keeps the selected catalog unambiguous while preserving historical files and metadata.
Use when: The user replaces a music library or asks to retire tracks. Set library.json active_set and active_track_ids, move old files under archive, update file paths, and keep a backup before mutation. A selected track can remain needs_review until its audio seam is verified.
Evidence: music.py scan reports 34 registered, 24 archived, and active mood counts from the 10 new cue tracks; archive contains 24 files; py_compile passes for music.py and score.py.
