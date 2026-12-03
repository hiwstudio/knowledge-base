---
title: FlowDeck native video capture must handle an Original size export chooser
tags: download, flowdeck, recovery, safety, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-07
---

What: A verified Flow video tile's Download action may open an export-size chooser; native capture must follow the explicit Original size choice, not assume the first click starts a browser download.
Why: The existing adapter could wait 110 seconds for a download that had never started; log26 exposed that timeout boundary, but lacked evidence to identify the exact live cause.
Use when: Native acquisition stalls after generation; distinguish no browser action from pending/rejected download candidates before altering filename/origin matching.
Evidence: HIWstudio/flowdeck-video-upgrade/STATUS.md records earlier successful Download media > 720p Original size recovery; FlowDeck 0.6.2 test_native_video_export.js exercises production selectors and direct/chooser paths; 12 suites pass.
Boundary: Chooser tests are simulated, not current live acceptance. Preserve the paid result checkpoint and recover with Resume; no Reset/regeneration, upscale guesses or browser-safety bypass.

## Update 2026-10-07 (codex)

What: Log35 confirms FlowDeck's explicit recovery selection bound both current biochar clips, and the adapter dispatched Download plus 720p Original size. It then paused after about 20 seconds with zero observed browser downloads, zero captured files and zero save receipts.
Why: The missing-action guard still ran after originalClicked became true. That premature exit confuses an export preparation wait with a missing final action; the log does not establish why Flow did not start its browser download.
Use when: FlowDeck 0.6.11 waits for stable Original size geometry before clicking once, applies the 20-second guard only before that click, monitors export/download for 120–180 seconds, and keeps the worker watch valid for that window plus 15 seconds.
Recovery: If manual Flow export works, Use downloaded videos accepts human-selected complete MP4s, validates structure/decoding, caches bytes under the existing prompt result identities, then Resume uses the shared folder writer without regeneration or filename/settings comparisons.
Evidence: C:/Users/ALLTRON/Downloads/flowdeck-log (35).json; FlowDeck/flowdeck/verification/video-export-wait-v0.6.11.json; source review of actuator, worker, orchestrator and panel.
Boundary: Stable-click and longer-wait changes have not been live verified. No tests or Computer Use were run for 0.6.11. A Save As dialog, provider error or failed native export still requires user evidence/action.
