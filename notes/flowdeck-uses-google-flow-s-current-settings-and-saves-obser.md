---
title: FlowDeck uses Google Flow's current settings and saves observed outputs
tags: flowdeck, images, settings, user-preference, video
project: FlowDeck
agent: codex
confidence: medium
created: 2026-10-06
updated: 2026-10-08
---

What: FlowDeck 0.6.6 follows Google Flow's current settings. The founder explicitly requested generate-and-save without x-count, aspect ratio, or video-duration matching.
Why: The image detector could report an X2 mismatch even when X2 was selected, including when the actual mismatch was shape. JSON settings are now optional metadata; readable UI count is only a bounded settle-time hint.
Use: Collect the observed new image/video batch, number image files by actual saved count, and select the first saved generated-reference seed when Flow produces multiple images. Identical content in separate new result identities is not a save failure.
Recovery: Preserve video submission baselines when settings metadata changes. At a video deadline, checkpoint all identified variations, save ready ones first, and Resume unfinished siblings using per-identity receipts rather than another Generate. Unknown identity pauses without sealing a partial batch.
Evidence: Production source and independent static diff review against the 0.6.5 backup; manifest and footer are 0.6.6. No automated tests or browser verification were run for this release.
Boundary: Complete MP4/decoded media and closed-write receipt checks still apply. Image deadline salvage retains the pre-existing partial-batch limitation. Founder prohibited further Computer Use; browser reload and live run are manual.

## Update 2026-10-08 (codex)

What: The owner requested an image-extension repair after log (36) showed repeated settings_mismatch. Active image FlowDeck is now 0.4.4; aspectRatio/outputsPerPrompt are JSON metadata, and only a readable current Flow count is a bounded settle-time hint. Save the observed stable new image batch and number files by actual count.
Why: Restoring image-only 0.4.3 also restored strict shape/count gates. The current good-mug JSON requested 16:9 landscape, while three errors reported a 288x512 (9:16 portrait) candidate; the old message misleadingly called 16:9 portrait and suggested checking x2. This was not evidence of an x2 setting mismatch.
How: Adapted the reviewed pure-image detector from the retired combined backup without importing video workflow code. Removed mismatch handling and JSON count/shape arguments; multiple seed variations save and the first supplies dependent references. Known ingredient/video posters and picker contexts are excluded, all pre-existing image sources remain snapshotted, and snapshotting now occurs immediately before Generate after prompt-entry rerenders.
Evidence: FlowDeck/flowdeck/verification-image-settings-0.4.4.json. All 14 image JavaScript sources parse; folder writer, image worker and panel files are unchanged. All 28 video-extension files match the owner-confirmed 1.0.6 backup. Image backup: backups/flowdeck-image-0.4.3-before-settings-policy-fix-20261008/flowdeck.
Boundary: No automated tests, Computer Use or paid generation by the agent. Live 0.4.4 generation/save awaits owner confirmation. The log does not identify whether the early 288x512 candidate was a final generated output or another thumbnail. Image Resume reruns a pending prompt; it does not automatically recover a generation rejected by the old mismatch check.
