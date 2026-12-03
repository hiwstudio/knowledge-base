---
title: UGC codex-imagegen reference conditioning was verified from an approved canonical portrait
tags: backends, codex, identity, image-generation, ugc
project: UGC
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: UGC's codex-imagegen backend accepts the owner-approved canonical face through referenced_image_paths and can produce new identity angles, expressions and a full-body candidate directly from it.
Why: the built-in tool supplies native reference conditioning; no separate API key or Grok CLI adapter is required. Declaring a dedicated agent-handoff backend keeps generation provenance accurate.
Use when: operating UGC from Codex. Read the request packet, use the immutable canonical parent for each view, copy returned images into the packet inbox, and leave the sheet pending owner approval. Never derive from a newly generated view.
Evidence: on 2026-10-13 Lesley's B master produced a passing three-quarter-left probe; evidence is work/lesley-wallace-derivation-check-2026-10-13/RESULT.md. can_derive was enabled only after that visual check. Nine direct-master candidates and exact prompts are in work/lesley-wallace__req-0002; 31 project checks pass.
Limit: visual capability validation, not a measured embedding-distance threshold or a multi-reference scene benchmark. Inspect individual outputs; a laugh request needed one targeted direct-master revision because the first result read as a posed smile.

## Update 2026-10-13 (codex)

What: For Lesley's four wardrobe candidates, UGC's codex-imagegen handoff used the approved full-body proportion sheet as input 1 and direct canonical parent, plus the approved B face/hair portrait as input 2 and an additional request_refs row.
Why: the body sheet locks proportions, but its temporary inspection bun and sportswear must not become public wardrobe/hair defaults. Explicit input roles let the face portrait restore the approved loose hair and identity while the new outfit follows its stored entity definition.
Use when: generating wardrobe masters after an owner has approved a body sheet. Set from_asset to the canonical body asset, add the face as an extra reference, keep tool input order consistent with refs_json, and specify the new clothes in the packet prompt. Leave candidates pending owner selection.
Evidence: four 1086x1448 candidates in UGC/work/lesley-wallace__req-0004 through req-0007, with both approved references recorded. A gallery shoe-height correction was regenerated from those canonicals, not from the unapproved first output. Visual QC checked continuity; this is not a numerical drift benchmark.
