---
title: WAR RANKED clip planners support multiple locked segments per rank
tags: clip-planner, multi-clip, war-ranked, waw, workflow
project: waw
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-10-01
---

What: Store every selected range as an item in a per-rank clips array; add segments repeatedly, then lock the set for that rank.
Why: Counter-focused episodes often need separate setup and payoff moments from the same fight source.
Use when: Extending a WAW per-rank clip planner or preparing selected source sections for Clipinn.
Details: Keep one source URL per rank, collect additional custom-source timestamps without asking for total runtime, and validate every segment against the verified runtime when one is known.
Compatibility: Migrate a previously locked single range into the first clips item; preserve an unlocked legacy range as the active selection instead of silently treating it as submitted.
Evidence: WAR RANKED 003 multi-clip planner and server validation, 2026-09-30.

## Update 2026-10-01 (codex)

Episode-local WAR RANKED v3 picks store multiple windows as an ordered `clips` array under each rank. For a verified source, each “Add this clip” action commits the current slider range and advances the next range; leave the set editable until the owner locks all clips for that rank. For an owner-supplied source, ask for one YouTube watch URL and repeated manual MM:SS in/out pairs; do not ask for source duration. The server validates every segment against the verified runtime, and the production extractor must fetch every selected segment, not only the first. “Complete my picks” requires all five rank sets locked and writes the canonical episode-local record. Test timeline and custom-source multi-clip paths without pressing Complete when using throwaway UI data.
