---
title: WAR RANKED exports use a known Downloads path for no-attachment handoff
tags: waw, war-ranked, clip-planner, handoff
project: waw
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: For WAR RANKED, discover the user's pick sheet at the stable Downloads path when they say selections are complete; do not ask for a JSON attachment.
Why: The standalone Clip Planner downloads a stable filename but cannot notify the chat or write into the workspace directly. The agent can read the export after the user returns, validate its episode/schema/ranges, and sync it into the episode package.
Use when: The WAW user says clips/picks are done. Read C:/Users/ALLTRON/Downloads/war-ranked-001-picks.json, compare exported_at, then update the episode's canonical war-ranked-001-picks.json.
Evidence: On 2026-09-29, the user supplied the path after exporting WAR RANKED 001; all five ranges were locked and countdown-rail was selected. The export was copied into the episode folder.
