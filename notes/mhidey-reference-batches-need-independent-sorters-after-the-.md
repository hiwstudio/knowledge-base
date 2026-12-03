---
title: Mhidey reference batches need independent sorters after the first batch is archived
tags: mhidey, products, flowdeck, workflow
project: mhidey-empire-2026
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

What: When new Mhidey product references arrive after the first photo dump has been archived, sort them with an independent batch script and manifest rather than rerunning the legacy sorter.
Why: The legacy sorter is tied to the original 56-file set; isolating a new manifest prevents archived photos from shifting indices or old product folders and catalogue entries from being rebuilt. Keep collage originals with products while giving Flow cropped color-specific references, and explicitly map duplicate inputs.
Use when: A later product-image batch is added after earlier references move to archive, especially when screenshots and multi-product collages are mixed in.
Evidence: The 2026-09-23 batch built 169 FlowDeck-ready product folders from 139 active photos; every input mapped, #90 identified as an exact duplicate of #89, and all 56 archived photos remained untouched.
