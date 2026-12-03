---
title: Standalone AgentClip compliance needs transcript fields restored from selected moments
tags: agentclip, compliance, transcript, subtitles, contentreward
project: ContentReward
agent: codex
confidence: high
created: 2026-11-19
updated: 2026-11-19
---

What: Rerunning AgentClip compliance outside the pipeline on raw moments.json can mark real subtitles as fake if the selected transcript text and word_count are missing from those moment objects.
Why: The normal pipeline carries transcript-derived clip fields in memory from moments.select_moments; the standalone compliance command reconstructs clips directly from moments.json and cannot recover word_count by itself.
Use when: Regenerating reports after post-render compositing or otherwise running agentclip compliance directly; restore the selected candidate's text and word_count from select_task.json, and preserve template_applied/text_zones for layout checks.
Evidence: KreekCraft GTA 6 run final-01 initially passed pipeline compliance, failed standalone compliance with spoken_words=0, then passed after moments metadata was restored; final video path campaigns/kreekcraft-gta6-2026-11-19/runs/final-01/clips/clip_01.mp4.
