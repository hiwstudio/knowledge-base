---
title: FlowDeck generation tracking must support placeholders before completed video discovery
tags: flowdeck, generation, identity, recovery, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-08
updated: 2026-10-09
---

What: FlowDeck Video must observe generation placeholders and card-wide progress independently of finished video discovery; completion still requires a genuine video component and exact recorded provenance.
Why: Owner log (6) proves the two selected canopy clips saved, then the fresh x2 survey-drone submission recorded generation_observation_started but zero generation_rendering_seen traces. Four historical bindings were missing and unfamiliar completed counts rose from four to six; those cards were correctly not adopted. The final missing-trace message does not prove a refresh caused the initial failure.
Use when: Generation completes but ownership tracking stays at zero. The old detector required flow-video-tile to exist and searched narrow generation labels inside that component. Version 1.0.6 watches outer-card placeholders, card-wide percentage/status/determinate progress, then requires a completed video. Removal, component replacement and conflicting provider IDs remain guarded.
Evidence: C:/Users/ALLTRON/Downloads/flowdeck-video-log (6).json and FlowDeck/flowdeck-video/verification-1.0.6.json. Ten JavaScript syntax parses pass and all 31 preserved image-extension hashes match.
Boundary: The log has no in-progress markup, so the precise missed placeholder/label is unknown. New automatic observation awaits owner-run acceptance; bounded recognized/unrecognized card/progress diagnostics were added for future evidence. No tests, Computer Use or paid generation were run by the agent. An unrecorded past transition cannot be reconstructed safely; explicitly select the existing survey-drone outputs and Resume without Reset.

## Update 2026-10-09 (codex)

What: Log (8) finally exposes the missed rendering markup: shot 7's two cards contain flow-video-tile, flow-pending-tile and flow-soupy-overlay, with no percentage/status labels. Both progress snapshots marked them rendering:false; the second snapshot shows different DOM nodes with no persistent aliases.
Why: FlowDeck Video 1.0.6 recognized text and determinate progress but not the explicit pending video component. Version 1.0.7 treats a visible flow-pending-tile scoped to one video card as rendering evidence, so these placeholders keep the observer waiting rather than triggering the no-progress timeout.
Use when: Recognize explicit provider pending components independently of progress labels. Continue to exclude images, hidden templates and generic loading spinners. Preserve exact ownership across remount; alias-free removed cards cannot safely be reattached by title, gallery order or count.
Evidence: flowdeck-video-log (8).json generation_progress_snapshot for good-mug-shot-07-motion-r01; flowdeck-video/src/flow.js generationProgress and src/selectors.js videoPending; verification-1.0.7.json syntax checks only.
Boundary: A fresh live run is still required. The new recognition cannot reconstruct old unrecorded transitions or guarantee continuity through identity-free card replacement. No Computer Use, paid generation or automated tests were performed.
