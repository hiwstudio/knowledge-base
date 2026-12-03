---
title: Alternate cut-reframe reels: seed unused moments, archive prior via prepare_rerender, backup moments-reel1.json
tags: viral-clip, cut-reframe, operator, versioning
project: viral-clip-engine
agent: grok
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

What: To make a second cut-reframe from scenes not already in the current reel: (1) compute reel_ranges on existing moments.json to see what was used; (2) backup full moments as moments-reel1.json; (3) rewrite moments.json with ONLY the unused scenes, scored so greedy reel_ranges keeps all of them (highest scores on shorter beats so a long high-score moment does not alone clear REEL_MIN and drop the rest); (4) re-run cut-reframe ? prepare_rerender archives prior "Cut reframe.mp4" / legacy cut-reframed.mp4 to "Cut reframe vN.mp4" without deleting history.

Why: User 2026-08-04 on Outdoor Boys arctic hot tent ? wanted another cut-reframe from scenes not in the first reel (hand test + bison hide + bed height). Alternate used snow science, mice/hair nests, car dead at 0F = 166s.

Use when: second or nth cut-reframe on an existing project from leftover moments.
