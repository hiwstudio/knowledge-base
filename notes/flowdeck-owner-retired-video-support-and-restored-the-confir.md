---
title: FlowDeck owner retired video support and restored the confirmed image-only 0.4.3 build
tags: flowdeck, images, rollback, user-preference, video-retired
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: On 2026-10-07 the FlowDeck owner explicitly cancelled the video workflow and requested restoration of the previously working image-only build after repeated save/Resume failures.
Why: Further video recovery changes were not meeting the user's need for a reliable image generator/saver; this request replaces the video-fix objective. Do not reintroduce video support without a new explicit request.
Current: C:/Users/ALLTRON/FlowDeck/flowdeck is the preserved confirmed image-only 0.4.3 build restored from HIWstudio/flowdeck-video-upgrade/backups/flowdeck-0.4.3-confirmed-image-before-clean-video.
Changes: Only README and schema/orchestrator retirement guards differ from the preserved build. Video JSON is rejected, stored video jobs cannot Resume as images, and replacing a stored video job uses the normal Load JSON confirmation.
Evidence: C:/Users/ALLTRON/FlowDeck/image-only-rollback-20261007.json compares all 31 files; no missing or extra files. Image actuator, detector, folder writer, worker and panel match the backup exactly.
Preservation: Complete 0.6.11 source archived in FlowDeck/backups/flowdeck-0.6.11-retired-for-image-rollback-20261007/flowdeck. No generated files or browser storage were cleared by the rollback.
Handoff: Reload Edge extension, refresh Flow, confirm 0.4.3, choose Images, load an image-job JSON and replace the prior video job if prompted, then Resume. No Computer Use, implementation tests or live run were performed during restoration.
