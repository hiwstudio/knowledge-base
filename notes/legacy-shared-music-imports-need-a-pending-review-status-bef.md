---
title: Legacy shared music imports need a pending review status before their first save
tags: music, library, review, seatpass, workflow
project: seatpass
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-06
---

What: The legacy shared music.py add command creates an active entry without a review status, while searches only exclude needs_review/archived. An owner-supplied track that has only numerical analysis must receive status=needs_review before the single library save, or use import-cue with a valid cue brief.
Why: Technical duration, loudness and beat measurements do not prove vocal-free content or actual listening approval. Default legacy registration would otherwise expose the new file to automatic selection immediately.
Use when: Importing owner-selected music for a project. Record the owner's explicit selection for manual use, preserve originals and hashes, and keep global auditory review state honest.
Evidence: C:\Users\ALLTRON\assets\music\music.py cmd_add/cmd_find; SeatPass production/acl-graphic-motion-2026-10-06/audio/music-library-registration-v3.json. Summer Spark was atomically saved needs_review; the scored exports passed -14.13LUFS/-1.54dBTP and picture-stream identity checks.
