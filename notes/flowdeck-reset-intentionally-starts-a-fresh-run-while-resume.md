---
title: FlowDeck Reset intentionally starts a fresh run while Resume recovers paid submissions
tags: flowdeck, recovery, reset, user-preference
project: FlowDeck
agent: codex
confidence: medium
created: 2026-10-06
updated: 2026-10-08
---

What: The user requested a FlowDeck Reset button to unload a messed-up job, then load its JSON again as a fresh run. Reset is intentional restart; Resume remains recovery of the existing paid submission.
Why: Loading the same job name reconciles completed prompts and video checkpoints, so reloading JSON alone cannot reliably start from scratch. Clear job metadata, prompt records (including video receipts/checkpoints), and the remembered save-folder handle before a fresh load.
Use when: Implementing or maintaining FlowDeck Reset. Block it during a live run, serialize job actions, and keep the runner marked active until final checkpoint writes settle. Wait for the prompts/kv reset transaction to commit; retain saved files, Flow media and diagnostic logs.
Evidence: FlowDeck 0.6.5 source adds panel Reset with confirmation, orchestrator reset/changeJob, DB resetJob, zeroed empty-state counters and a version bump. Source review only; no tests or browser verification were run. Backup: C:/Users/ALLTRON/FlowDeck/backups/flowdeck-0.6.4-before-reset-20261006/flowdeck.
Boundary: Reset discards recovery state; the next video run may use credits again. The user explicitly prohibited further Computer Use for this FlowDeck work, so extension reload, Flow refresh and UI acceptance must be handed to the user.

## Update 2026-10-08 (codex)

What: The owner also requested Reset for the separate image extension; image FlowDeck 0.4.5 now unloads the queue, progress, generated-reference paths and remembered output-folder handle before loading the JSON fresh.
Why: Same-name JSON loading reconciles prior completion, so a deliberate restart must clear both hot metadata and prompt storage. Saved files, Flow media and logs are retained; a fresh Resume generates prompts again.
Use when: Keep Reset blocked until generation, saves and final checkpoint writes settle; serialize load/resume/retry/reset actions and wait for the prompts/kv transaction commit. Scope browser download acknowledgments to fresh request IDs so an old completion cannot settle a new job with the same prompt ID.
Evidence: Image 0.4.5 source, verification-image-reset-0.4.5.json and backup flowdeck-image-0.4.4-before-reset-button-20261008. All 14 JS files passed node --check; all 28 video files match the owner-confirmed 1.0.6 backup. No tests or live UI execution were performed.
Boundary: The image runner still generates pending prompts again on Resume; video recovery behavior remains in the separate video extension. The owner prohibited Computer Use, so owner reload/refresh and live acceptance remain necessary.
