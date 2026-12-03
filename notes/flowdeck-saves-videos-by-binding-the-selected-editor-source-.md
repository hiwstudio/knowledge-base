---
title: FlowDeck saves videos by binding the selected editor source and caching complete MP4 bytes
tags: download, flowdeck, recovery, save, video
project: FlowDeck
agent: codex
confidence: medium
created: 2026-10-07
updated: 2026-10-07
---

What: FlowDeck 0.6.9 retrieves a selected video's observed editor player source and caches complete, decoded MP4 bytes before invoking the same folder writer used by images.
Why: A generated gallery thumbnail proves generation but supplies no MP4 bytes. Requiring its UUID or generated title to equal the video URL/export filename can prevent acquisition before any folder save happens.
Use when: Keep gallery identities and source/editor bindings separate; fetch the observed source while the editor is open, fall back to native Original size, and reuse the cached Blob after a folder failure.
Recovery: Refresh an entirely unsaved legacy batch only when the complete old inventory still accounts for every historical card and the observed new batch; keep partial save receipts and per-result bindings unchanged.
Evidence: Log33 records two existing results, zero saved files and three editor inspections blocked at media-ID lookup. The source changes are recorded in FlowDeck/flowdeck/verification/video-source-retrieval-v0.6.9.json.
Boundary: Source review only; no tests or browser verification were run for 0.6.9. Reload extension, refresh Flow, return to original All media gallery, Resume and inspect actual saved MP4s before claiming live success.

## Update 2026-10-07 (codex)

What: Log34 confirms 0.6.9's observed-source recovery did not acquire or save any MP4. All three inspected editors reported no readable source, readyState 0, no proof and no poster.
Why: The visible editor-player route was an additional dependency; its absence from these diagnostics does not prove the original video is missing. The old gallery links also could not establish selection ownership.
Use when: FlowDeck 0.6.10 sends an identified current result directly through gallery Download / Original size. A previously journaled full player URL remains reusable; complete acquired MP4 bytes are still cached before the shared folder writer.
Recovery: For an unrecoverable paused batch, let the human select its current video thumbnails. Journal those locators under the existing result identities before Resume rather than repeatedly scanning unbound editors.
Evidence: C:/Users/ALLTRON/Downloads/flowdeck-log (34).json and FlowDeck/flowdeck/verification/video-native-selection-v0.6.10.json.
Boundary: Neither 0.6.9 nor 0.6.10 has live save acceptance for this batch. 0.6.10 received source review only; no tests or Computer Use were run.
