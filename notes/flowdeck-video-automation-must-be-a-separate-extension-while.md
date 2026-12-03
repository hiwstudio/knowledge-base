---
title: FlowDeck video automation must be a separate extension while preserving image-only FlowDeck
tags: architecture, extension, flowdeck, user-preference, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-08
---

What: The owner explicitly requested a separate video extension after restoring image-only FlowDeck. Preserve C:/Users/ALLTRON/FlowDeck/flowdeck (0.4.3); new video work belongs in the sibling flowdeck-video folder, with its own manifest and database.
Why: Repeated combined video fixes destabilized the working image workflow. The video queue uses current Flow settings, checkpoints before Generate, caches retrieved MP4 bytes and verifies final writes; Resume must recover existing paid submissions.
Use when: Continuing FlowDeck video development or preparing an Edge handoff. Do not merge video back into the image extension. Computer Use remains forbidden unless the user changes that instruction.
Evidence: New FLOWDECK VIDEO 1.0.0 source and README; all 31 image files retain their pre-build SHA256 hashes. Initial 18 simulated tests passed before final review fixes. No live Flow acceptance has been performed; reliability is not yet confirmed in the browser.

## Update 2026-10-08 (codex)

What: On 2026-10-08 the owner explicitly authorized changing the image extension to fix log (36)'s settings mismatch. Active image code is now 0.4.4; its previous 0.4.3 version is preserved in backups/flowdeck-image-0.4.3-before-settings-policy-fix-20261008/flowdeck.
Use when: Maintaining the separate image/video products. The original image-before-video-extension.json still records the historical 0.4.3 hashes; differences from that old baseline are now authorized image settings-policy changes, not accidental video-work edits.
Evidence: flowdeck/verification-image-settings-0.4.4.json records nine changed image baseline files and all 14 source syntax checks. All 28 files of the separate owner-confirmed video 1.0.6 extension remain identical to its working backup.
Boundary: Image 0.4.4 live acceptance is pending. Keep the extensions independent and preserve the working video build. The user prohibition on Computer Use remains in force.
