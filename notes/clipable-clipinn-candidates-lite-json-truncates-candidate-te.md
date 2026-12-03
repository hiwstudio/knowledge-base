---
title: ClipAble clipinn candidates.lite.json truncates candidate text at 900 chars, so window ends cannot be judged from it
tags: clipable, clipinn, scoring, operator, moments
project: clipable-195
agent: operator
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: In clipinn projects/<job>/candidates.lite.json every candidate text field is cut at 900 characters (169 of 173 in clipable-195 are exactly 900). A window's real closing sentence is therefore invisible; only the opener can be judged from the file.

Why: The scoring brain (Hermes operator mode) must hard-disqualify mid-sentence cut / not-self-contained / filler open from the opener, and trust clipinn's existing sentence-snapped boundaries for the tail. Treating a trailing comma or half-word as a bad end is a false reject.

Use when: scoring clipinn candidates and deciding whether a window ends mid-sentence.

Evidence: clipable-195 (job 195, Forbes TXnuTCHimoY) 2026-09-30; DB row: clip_min_s=65 clip_max_s=180 max_clips=3 min_score=6.5 style=blur captions_pos=top.
