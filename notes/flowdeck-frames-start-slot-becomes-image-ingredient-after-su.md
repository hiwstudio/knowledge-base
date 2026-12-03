---
title: FlowDeck Frames start slot becomes Image ingredient after successful attachment
tags: computer-use, flowdeck, hiw, preflight, selectors, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-05
---

What: Flow Frames changes its occupied Start button to Image ingredient, containing an Ingredient image graphic. The swap-frames and End controls remain beside it.
Why: An empty-slot label matcher for Start/Add start frame cannot find the slot after successful image attachment. It times out despite the correct thumbnail being visibly attached; generic ingredient guards may also mistake a legitimate start frame for an unsupported Ingredients-mode reference.
Use when: Fixing FlowDeck Frames attachment verification. Recognize both empty and occupied slot states within the verified Frames control group, distinguish the start slot from an end slot/ordinary ingredients, and verify identity without requiring the old empty label. Do not remove the frame or spend generation credits to diagnose this.
Evidence: Live Windows computer-use inspection of Edge on 2026-10-04, project 9086e710-cf47-4954-937f-f71ef09653b8. UIA showed Image ingredient with Ingredient image, followed by Swap first and last frames and End. Screenshot showed the uploaded Theo thumbnail in the left start slot while FlowDeck 0.5.1 was paused on selected-asset verification timeout. No Generate action was taken.
Boundary: This establishes the occupied-slot label transition, not current source URL equality or live video capture/save support. The code fix remains to be implemented and verified.

## Update 2026-10-05 (codex)

What: Occupied Flow Frames slot recognition must be independent of preview decoding and alt text; exact image-content verification remains a separate pre-submit requirement.
Why: Log (22) under 0.5.10 changed Start to Image ingredient / Swap / End, but an 8s decoded-preview timeout left zero recognized thumbnails. The selector required a decoded img with exact Ingredient image alt just to identify the occupied slot, obscuring slow or changed previews.
Use when: Identify the exact structural slot, exclude its loading previews from stray-reference checks, await a unique visible decoded image, then require selected media UUID or exact bytes/pixels before Generate. Unknown/ambiguous content must still block.
Evidence: 0.5.11 separates recognition/readiness, waits up to 45s, and emits sanitized per-image readiness diagnostics. All 19 suites and 15 syntax checks pass, including simulated 14s decoding with original/changed alt and never-ready zero-paid guards; HIWstudio/flowdeck-video-upgrade/video-smoke-r05/log22-audit-r01.json pins source hashes.
Boundary: The export does not reveal actual thumbnail markup or definitively prove slow decoding versus changed alt. r05 was not submitted; the six-candidate failure in the same export was earlier 0.5.9 r04. Live full-cycle download remains unaccepted; no agent browser use or generation.
