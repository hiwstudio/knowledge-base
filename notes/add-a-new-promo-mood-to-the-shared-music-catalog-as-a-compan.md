---
title: Add a new promo mood to the shared music catalog as a companion pair in cues.json, not a project-local track
tags: music, cues, promo, advertising, workflow
project: verafab
agent: claude-code
confidence: medium
created: 2026-11-30
updated: 2026-11-30
---

What: The shared library had no upbeat commercial cue (all 12 cues are explainer/doc/sport moods). Added a "promotion" family: good-news (112 BPM A major Afro-pop, roles good-news/offer/celebration/call-to-action/promo-hook) and warm-invitation (roles reassurance/invitation/brand-introduction), linked as companions. Ran `music.py cues --out PROMPTS.md`. tests/test_score.py had hardcoded 12 cues, so it now checks >=12 with unique ids. A make_plan dry run picked the right cue per section (needs_audio until audio is imported).
Use when: a promo/ad needs music the catalog lacks. Add cues with unique roles, regenerate PROMPTS.md, run the tests, then hand the user the `music.py cues --cue <id>` prompt text to generate.
Evidence: company-art/projects/verafab-2026-09-10/video/MUSIC-PROMPTS.md
