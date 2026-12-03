---
title: UGC room review must check daylight and decor as well as layout
tags: ugc, environments, image-generation, consistency, qc
project: UGC
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-10-14
---

What: UGC room candidates can match layout while violating environmental constraints: Lesley's first living-room pass inserted a hard sun patch and a plant despite soft north-daylight/no-plant instructions.
Why: shared shell/plan reference conditioning does not guarantee lighting, decorative negatives, window details or furniture remain exact; visual QA must check each independently.
Use when: deriving room masters from approved home shell and authored plan. Correct failures with explicit constraints and the same approved inputs, not by chaining an unapproved room into later canonical work.
Evidence: UGC/work/lesley-wallace-room-review-2026-10-14/manifest.json and REVIEW.md preserve the first alternate, exact corrected prompt and approved input lineage; the corrected living view removed the direct-sun patch and plant. Art/furniture details also varied, so review it as a whole new candidate rather than assuming a lighting-only pixel edit.
