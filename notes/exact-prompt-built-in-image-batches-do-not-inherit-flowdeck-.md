---
title: Exact-prompt built-in image batches do not inherit FlowDeck aspect ratio metadata
tags: imagegen, mixfix, aspect-ratio
project: mixfix-engine
agent: codex
confidence: high
created: 2026-09-25
updated: 2026-09-25
---

What: Built-in image_gen exact-prompt batches can return varied landscape dimensions; the exposed tool has no size or aspect-ratio argument.
Why: aspectRatio in a FlowDeck JSON is separate metadata and is not passed when only its exact prompt string is submitted.
Use when: Generating MixFix stills with a strict verbatim-prompt requirement; verify dimensions and report deviations rather than claim uniform 16:9.
Evidence: alltron-al0003-bugatti-w16 batch returned 1774x887, 1672x940/941, and 1536x1024 PNGs from 11 unchanged prompts.
