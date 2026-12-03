---
title: FlowDeck occupied start-frame retry must clear then reopen and verify image content
tags: flowdeck, hiw, identity, retry, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-05
---

What: FlowDeck log (9) confirms occupied start-slot recognition passes in 0.5.2, but clicking that Image ingredient control clears it rather than opening the picker.
Why: Retry must remove only the identified start frame, wait for the new empty Start control, and then open it. Picker and attached-image source URLs are not sufficient content identity evidence when they differ.
Use when: Version 0.5.3 clears then reselects the exact filename and accepts equal image-byte hashes or equal full-resolution decoded RGBA hashes plus dimensions; fuzzy visual similarity is not accepted. Preserve the selected image before its picker row disappears.
Evidence: Log (9) transitions startThumbnails 1 to 0 after the occupied-slot picker timeout; nine regression suites pass with remove-then-open, differing URL/same content, mismatch, fetch failure, and a no-generation verifier.
Boundary: URL mismatch mechanism and full live attachment acceptance require the new verifier; mock tests are not end-to-end live proof. No paid generation during the patch.

## Update 2026-10-05 (codex)

What: Native Flow media identity links different image representations: named grid img[data-media-id] UUID equals the attached start-frame CDN /image/<UUID> path. The exact named picker thumbnail has no direct ID but its full source URL equals the named grid image URL.
Why: On 2026-10-05 live Edge Elements inspection proved the same asset had an ASB preview and Flow content-CDN representation; log (10) reports unequal bytes and decoded pixels despite equal dimensions. Exact pixel hashes alone falsely block the correct asset.
Use when: Prefer a valid native media ID. Resolve a picker row only via direct ID, known Flow CDN path, or BOTH exact full source URL and exact grid-container filename. Recheck attached ID after typing. Never infer identity from ASB tokens, filename substring, nearby images or visual similarity.
Evidence: frame-identity-live-findings-r01.json in HIWstudio/flowdeck-video-upgrade; 0.5.4 tests cover exact named bridge, spoofed domains, conflicting/ambiguous IDs, changed-after-typing IDs and zero-generation verification; ten suites pass.
Boundary: Native ID confirms asset identity, not every pixel transformation or final render quality. Unknown IDs retain strict byte/pixel fallback. No generation used to obtain this evidence.
