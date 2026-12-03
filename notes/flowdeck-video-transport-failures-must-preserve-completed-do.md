---
title: FlowDeck video transport failures must preserve completed download tickets before fallback
tags: download, flowdeck, identity, recovery, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: FlowDeck Video 1.0.6 log (8) completed seven prompts with fourteen distinct final MP4 hashes, but confirmed duplicate temporary downloads for shots 2, 3 and 6. Each second clip exists twice byte-identically in Downloads/FlowDeck Video/staging; all fourteen final project files match their receipts.
Why: Each of those shots logged browser_download_ready, then an asynchronous message-channel/receiving-end failure before byte verification. flow.js:540 treats an untyped transport error as source failure, clears the durable ticket and source URL, then starts native export. Native waits and later Resume URL retries create duplicate acquisition. Worker termination/reload cause is not established by the log.
Use when: Repair transport recovery by preserving the result ticket and retrying status/byte reads for the same download before any new export. DOWNLOAD_RECOVER sourceFallback currently covers only the ten seconds before native fallback, which is too narrow when byte-transfer failures occur roughly one minute after the URL ticket.
Evidence: C:/Users/ALLTRON/Downloads/flowdeck-video-log (8).json; C:/Users/ALLTRON/FlowDeck/diagnostics/flowdeck-video-log-8-review-20261009.json includes final and staging SHA256 checks, current-job-only events and source locations. Four source failures total; shot 7 had NETWORK_FAILED plus no rendering trace and manual selection.
Boundary: Fourteen different file hashes rule out byte-identical final duplicates; redacted source aliases cannot prove visual scene correctness or the live selected-player identity. Investigation changed no extension source and used no Computer Use or paid generation.

## Update 2026-10-09 (codex)

What: Authorized repair is implemented in separate FlowDeck Video 1.0.7. Bounded message retries reuse the same ticket/offset for download operations only; Generate, clicks and uploads are never automatically replayed. Completed browser download ID/size is checkpointed before byte transfer and checked on Resume and each chunk.
Why: URL acquisition no longer catches transport, read, decode or unknown failures and falls into native export. All those failures keep the existing ticket. Only explicit DOWNLOAD_FAILED or an expired native action with no browser download allows retirement; a completed-ticket guard blocks retirement. Confirmed URL failures receive at most two automatic retries per acquisition.
Use when: Maintain typed failure boundaries and durable same-ticket recovery. Legacy native fallbacks may recover a completed URL ticket across the full exact submission/result history; ambiguous candidates still stop for explicit recovery. Keep source ownership and duplicate-byte guards intact.
Evidence: flowdeck-video/src/storage.js, worker.js and flow.js; verification-1.0.7.json records all ten source files passing node --check, image 0.4.5 unchanged across 33 files, unchanged queue/file/reference adapters and no tests or Computer Use. Backup: backups/flowdeck-video-1.0.6-before-transport-recovery-fix-20261009/flowdeck-video.
Boundary: Live acceptance of 1.0.7 is pending owner reload/refresh and use. Transport retry cannot guarantee recovery from a removed extension or irretrievably missing local file; those conditions retain the checkpoint and pause.
