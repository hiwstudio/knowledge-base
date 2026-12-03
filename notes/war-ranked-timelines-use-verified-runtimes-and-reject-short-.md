---
title: WAR RANKED timelines use verified runtimes and reject short pages
tags: clip-planner, war-ranked, waw, youtube
project: waw
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: Never seed a WAR RANKED source timeline with a guessed or placeholder duration; display only an observed runtime in MM:SS.
Why: A wrong total distorts slider scale and can silently make exported in/out points invalid. A playable YouTube watch page may still be only a short clip, so verify both the duration and the full-length requirement.
Use when: Adding or repairing curated fight sources in the WAW clip planner. If runtime cannot be verified, leave the timeline disabled and require source replacement or verification.
Evidence: On 2026-09-29, the planner's five 10:00 placeholders included a Blaydes/Lewis page showing 11:24, two watch pages showing 00:15, one unplayable page, and one page with no exposed runtime.

## Update 2026-09-29 (codex)

Update/correction: a 00:15 timer visible on a YouTube player may be a pre-roll advertisement, not the video runtime. Confirm the source duration from the search-result metadata or after the ad transitions to the actual video; do not reject a full-fight source based on the ad timer. The 2026-09-29 planner check ultimately verified five source runtimes: 05:01, 13:12, 11:24, 05:07, and 11:40.
