---
title: FlowDeck direct download tracking must use the API-issued ID rather than pending filename metadata
tags: download, edge, flowdeck, recovery, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: FLOWDECK VIDEO direct downloads must be tracked by the persistent ID returned by downloads.download(). A pending filename, browser-renamed target or absent optional byExtensionId is not a second ownership requirement for that ID. Lost-ID recovery still requires the staging token, recorded time/source and valid attribution when present.
Why: flowdeck-video-log (2).json shows gallery recovery succeeded, then a source download was rejected before reading its bytes and a native menu fallback timed out. A new valid staging MP4 completed after that rejection. The log does not establish whether filename or attribution caused the rejection; both redundant conditions are handled in 1.0.3.
Use when: Keep explicit source/attribution conflicts with diagnostics, wait for finalized file details and recover an immediately preceding completed source ticket behind an unused legacy native fallback. New tickets carry submission/result bindings. Preserve exact observed MP4 source aliases across remount; never assume thumbnail UUID equals MP4 UUID. One unacquired remainder can be linked only when every other historical/sibling clip is accounted for; saved/cached bindings stay intact.
Evidence: FLOWDECK VIDEO 1.0.3 passes 57 tests including pending/renamed filenames, absent metadata, native labels, lost-ID recovery, discarded-source recovery, source aliases and partial-result guards. New 7d0840b2-7cb2-4147-b69c-ca8201c6242f.mp4 is 330196 bytes, SHA256 58d0a2a0a1b1e7ddaf085fb9fc2d7dec7677dc3fec5d620c49f427bc9f8be569, 360x640 H.264, 6.013968 seconds; ffprobe and full ffmpeg decode passed. Chrome downloads API documents optional attribution and persistent IDs. All 31 image-extension hashes remain unchanged. Live final folder saving still needs owner confirmation; no Computer Use was used.

## Update 2026-10-07 (codex)

What: Owner-run FLOWDECK VIDEO 1.0.3 has now successfully recovered and saved both outputs of one existing video prompt. Track direct downloads by the API-issued ID; use strict staging-token/time/source checks only for lost-ID recovery.
Why: The cumulative log (3) ends with queue and prompt done, two receipts and no final error. Download 94 was restored from the unused legacy fallback, its local bytes verified, and a new browser source download 96 supplied the second clip.
Use when: Preserve the recorded paid submission while recovering downloads and saving. Prior errors in a cumulative log do not override a completed final state. Do not extrapolate this acceptance to fresh 1.0.3 submissions, multiple prompts or the native Original size route.
Evidence: Both final production MP4 files exist and their SHA-256 hashes match the receipts: 330196 bytes / 58d0a2a0a1b1e7ddaf085fb9fc2d7dec7677dc3fec5d620c49f427bc9f8be569 and 324272 bytes / c8f77e0e99263b7c6607aceddab887c2c78cb908210b2eeb3ba8987ba7ff9882. ffprobe reports H.264 360x640 and 6.013968 seconds each. The original submission token remains b53086ef-f8b3-4527-9d27-ad79eda8d14d. Verification artifact and README updated; no code changes, Computer Use or agent-submitted generation.
