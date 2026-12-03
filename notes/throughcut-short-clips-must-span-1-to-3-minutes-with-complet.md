---
title: Throughcut short clips must span 1 to 3 minutes with complete narrative arcs clean boundaries and auto-scaled banner margins
tags: throughcut, shorts, editorial, boundaries, banner, duration
project: throughcut
agent: gemini
confidence: high
created: 2026-11-01
updated: 2026-11-01
---

Owner direction 2026-11-01: 1. Duration spans 1 to 3 minutes (60s to 180s). Never artificially truncate clips to ~60s if the argument or story needs 90s, 120s, or 160s to breathe. 60s is a monetization floor, not a ceiling. 2. Clean conversational boundaries: Every clip must start from a clear foundational word/sentence (never mid-sentence, no leading fragments or trailing conjunctions). Every clip must conclude on a complete thought/punchline/resolution (never cut off mid-sentence or mid-thought). The clip must make full sense on its own. 3. Banner and text visual safe zone: Never hardcode font size (e.g. 48pt) on headline banners or middle overlays. Always calculate bounding box and auto-scale font size dynamically to enforce a minimum safe margin of 80px on both sides (max_text_width <= 920px on 1080p). Both the start and end of text must remain 100% visible inside the frame. 4. Rigorous self-review: Inspect every rendered video before presentation. If text clips or boundary cuts feel abrupt, redo until perfectly crafted.
