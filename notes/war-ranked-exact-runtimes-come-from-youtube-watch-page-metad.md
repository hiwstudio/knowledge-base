---
title: WAR RANKED exact runtimes come from YouTube watch-page metadata
tags: waw, war-ranked, youtube, clip-planner, runtime
project: waw
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: For each curated WAR RANKED full-fight source, read exact runtime from the direct YouTube watch page's `meta[itemprop="duration"]` ISO-8601 value, then format as MM:SS for display and integer seconds for the timeline.
Why: Search-result duration labels may round to whole minutes, and the player may expose a preroll-ad duration instead of the fight upload's length.
Use when: Before a full-fight candidate receives a selectable planner timeline; separately verify it is a standard watch page, complete fight upload, and accurately attributed uploader.
Evidence: Five WAR RANKED 003 watch pages returned PT13M9S, PT19M11S, PT14M54S, PT28M55S, and PT26M32S, matching the runtimes displayed in the episode planner.
