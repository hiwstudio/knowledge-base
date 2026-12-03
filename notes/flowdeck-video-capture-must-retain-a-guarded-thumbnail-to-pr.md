---
title: FlowDeck video capture must retain a guarded thumbnail-to-preview binding
tags: flowdeck, identity, preview, recovery, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-08
updated: 2026-10-08
---

What: FlowDeck Video 1.0.5 binds capture to an exactly selected card, then permits only its continuously observed thumbnail-to-player hover transition. A removal, changed provider ID or conflicting identity invalidates continuity; remount recovery still needs exact aliases.
Why: Log (5), exported from 1.0.4, records an explicit two-canopy-clip replacement followed by DOUBLE_CLICK control timeout and RESULT_UNAVAILABLE before any new download or save. Source review found repeated thumbnail-only lookup after hover, players scoped only inside the custom video component, and outer-host geometry assumptions. Redacted aliases and absent DOM snapshots do not prove which live UI change occurred.
Use when: A verified video tile is selectable, but hover/editor/export lookup loses it. Scope poster/player/control queries to that one card while excluding nested cards and pickers; allow visible child geometry, wait for decoded metadata, and retain private alias fingerprints/player readiness in diagnostics.
Evidence: C:/Users/ALLTRON/Downloads/flowdeck-video-log (5).json; C:/Users/ALLTRON/FlowDeck/flowdeck-video/verification-1.0.5.json. Ten source syntax parses pass; all 31 image-extension hashes match the preserved baseline.
Boundary: No automated tests, Computer Use or paid generation performed. The source repair awaits an owner-run live Resume. Keep the original paid submission, completed tickets, caches, duplicate-source/hash checks and save receipts; do not Reset for capture recovery.

## Update 2026-10-08 (codex)

What: Owner log (6), exported from FlowDeck Video 1.0.5, accepts the guarded preview handoff and browser-backed saving for two explicitly selected existing canopy clips. The first records selected_preview_handoff; downloads 521 and 522 both reach verified byte transfers and final receipts.
Why: This separates the now-working capture/download/writer from the next prompt's failed generation attribution. The next x2 survey-drone submission recorded zero rendering traces and never acquired any result; the cumulative earlier failures do not invalidate the two new receipts.
Evidence: Actual HE01-canopy-motion-02.mp4 and -03.mp4 in the Throughcut hidden-earthworks revision output exist. Their distinct SHA-256 hashes match receipts (1a8a03895b1803e0d1ba3628778821a93c93b89ef02522024bb6b51a372df30c and c2548a6b22d56e61aee7b80b698fcacecee7e1b9e3d5ba1d69c282d4c74a1dd1). ffprobe reports H.264, 720x1280, 6.000-second video for both, with 6.013968-second containers.
Use when: Assessing release acceptance. Capture of explicitly selected clips is accepted; automatic fresh-generation ownership across prompts remains a separate unresolved live boundary. See FlowDeck/flowdeck-video/verification-1.0.6.json.
Boundary: No agent browser operation, automated test or paid generation. Preserve the original paid submissions; recover the existing survey-drone clips through explicit selection rather than Reset.
