---
title: FlowDeck video recovery needs exact poster and permanent media ID aliases
tags: flowdeck, identity, recovery, safety, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-07
---

What: Keep exact poster and permanent media-ID aliases for a verified Flow video result; a single primary identity can fail after gallery remount or an ID upgrade.
Why: Poster-ready results may later gain a permanent ID. Preserve the exact alias link and journal newly verified IDs before native download while keeping original canonical receipt IDs.
Use when: Resume fails at recorded-card lookup after refresh. Wait briefly for remount, compare exact aliases, reject conflicting IDs/duplicate matches, and expose redacted expected/current fingerprints.
Evidence: FlowDeck 0.6.3 test_native_video_recovery.js uses production gallery/selectors/actuator; test_clean_video_queue.js proves alias persistence before capture; all 13 suites pass. Log27 shows immediate lookup failure, not the specific underlying identity change.
Boundary: Titles, position, visual similarity or discarded opaque ASB tokens cannot prove ownership. Unknown rotation remains blocked; current live automatic saving is not yet accepted. Paid result checkpoints must survive; never regenerate on recovery.

## Update 2026-10-06 (codex)

What: FlowDeck 0.6.4 resolves a legacy video checkpoint from its explicit flow-content.google/image/<UUID> poster and acquires only an editor original at flow-content.google/video/<the same UUID>.
Why: Refresh replaced the gallery poster with an opaque ASB proxy; exact poster lookup failed although the original still existed. The editor asset UUID differs from the media UUID. Never decode ASB or use title, position or appearance as identity.
Use when: Resume cannot find a recorded video in a proxy gallery. Inspect existing editors in the submitted project, match the original CDN media UUID, persist aliases before acquisition, restore the gallery, then validate the MP4 and close the usual folder write. Keep native Download / Original size as a verified-card fallback.
Evidence: Log29 reports video_original_resolved, video_original_acquired, video_saved and prompt_committed without Generate. Live Edge showed DONE 1/1 and completion persisted after refresh; output video/theo-clean-video-r01-01.mp4 is 941388 bytes, 1280x720 H.264, 6.000s video, SHA256 b09993dba567d2b4e9607230579c50d00ff8594c185206ab6cfd200bc126568f, identical to Flow's native original. Fourteen regression suites and fifteen source syntax checks passed. Local evidence: C:/Users/ALLTRON/FlowDeck/flowdeck/verification/video-save-v0.6.4.json.
Boundary: Live acceptance covers one existing result's recovery and automatic saving, not a new paid generation or multi-output batch. Signed resource URLs are not exported; mismatched media IDs, project changes, ambiguous identities and invalid payloads remain blocking conditions. Preserve the paid submission rather than regenerate.

## Update 2026-10-06 (codex)

What: FlowDeck 0.6.4's exact-CDN-original capture now has live acceptance for both existing-result recovery and a complete fresh x1 Frames video workflow.
Why: Verification of recovery alone did not prove that a newly submitted result would acquire its permanent media alias and reach the same automatic folder writer. The fresh job exercised that full path successfully.
Use when: Assessing the current video release or deciding what still needs live coverage. Keep the exact media UUID verification, journal-before-acquisition, MP4 validation and closed-write receipt rules; the remaining acceptance boundary is multi-output or multi-prompt batches.
Evidence: The user ran clean-video-r02 in a new empty Flow project. Log30 records verified reference attachment, prompt entry, one registered Generate, original resolution/acquisition, video_saved and prompt_committed. Panel DONE 1 completed, 0 remaining; H.264 1280x720, 6.000s video, 926230 bytes; actual SHA256 e81bd84e9c7bd9f7b355a25044243b01c38f7dbed7fc1cd44a355c82c060036b matches the saved receipt. Full evidence: C:/Users/ALLTRON/FlowDeck/flowdeck/verification/fresh-video-workflow-v0.6.4.json.
Boundary: One fresh x1 Frames job and one existing-result recovery passed live. Do not claim live batch acceptance from local regression tests.

## Update 2026-10-07 (codex)

What: Gallery/poster identity and MP4 payload identity are separate resources; keep exact result aliases for ownership without requiring their UUID to equal the player's MP4 UUID.
Why: The earlier successful shared-ID example became an overly strict requirement. Log33 inspected three editors but stopped before acquisition because none exposed the recorded thumbnail ID as its video URL ID.
Use when: Open a freshly verified gallery result, persist its observed editor/source binding separately from canonical receipt identity, then retrieve its actual player source. A recorded editor or explicit poster/player link can recover an older locator.
Evidence: C:/Users/ALLTRON/Downloads/flowdeck-log (33).json; FlowDeck 0.6.9 source review and verification/video-source-retrieval-v0.6.9.json.
Boundary: Thumbnail=MP4 UUID equality is only a legacy recovery fallback. Titles, visual similarity and arbitrary position do not establish ownership. The new source adapter has not been live verified.
