---
title: WAR RANKED custom source entry belongs inside each rank row
tags: waw, war-ranked, clip-planner, workflow
project: waw
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: In WAR RANKED, custom replacement sources belong inside each existing rank row, not in a separate global add-source form.
Why: The row already supplies the matchup and rank, so asking the operator to re-enter either creates unnecessary friction and can misassign a clip.
Use when: Editing the WAR RANKED clip planner or designing source selection for a ranked episode.
Evidence: Owner clarification 2026-09-29; implemented in clip-planner.html with per-row YouTube URL, runtime, MM:SS in/out, and save-and-lock.
