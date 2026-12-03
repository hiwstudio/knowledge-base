---
title: FlowDeck compact Frames preflight must recognize Start End Swap without guessing project identity
tags: credits, flowdeck, hiw, preflight, safety, selectors, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-05
---

What: A real FlowDeck video setup probe on 2026-10-04 exposed normalized Start, End and Swap first and last frames labels, not separate Video/Frames or Add start frame labels.
Why: Compact Frames controls can establish mode while the settings selector is closed. Short Start/End labels alone are not sufficient; require an exact swap-frames control and unambiguous slots in the prompt scope.
Use when: Continuing FlowDeck video tests. Version 0.5.1 handles this trio, shares one named-project-segment UUID parser across preflight/submit/recovery, and exports version, pathname, expected/current project IDs and raw control text/aria.
Evidence: C:/Users/ALLTRON/Downloads/flowdeck-log (4).json, exported 2026-10-04T21:59:16.471Z; all nine regression suites pass including compact/no-swap/duplicate-slot/nested/wrong-project cases.
Boundary: The first probe did not submit video. It also flagged project mismatch but omitted pathname, so wrong project versus fixed-offset parser error remains unproven. Never blame the user's project or bypass its check without current-path evidence. Mock success is not live generation/save acceptance.

## Update 2026-10-05 (codex)

What: Compact Frames Start/End/Swap proves mode, not selected duration, aspect or output count. Read the exact Settings trigger summary and compare all three with the job before admitting a paid run.
Why: Log (20) recorded Video 720p 8s crop_16_9 x1 while r03 requested 6s/16:9/x2, yet mode-only preflight returned ok and submitted once. No originals were acquired or saved.
Use when: Maintaining FlowDeck preflight. Pass the full settings contract through submitPrompt and recheck before attachment, after typing and immediately before the paid click; missing/ambiguous/changed summaries must block without generating.
Evidence: FlowDeck 0.5.8 has 16 passing suites; regression cases reproduce the real 8s/x1 label and assert zero paid actions for wrong, post-type-changed and last-moment-changed settings.
Boundary: Gallery candidate counts 3 to 4 are not proof of generated clip count. Source-empty historical nodes also need runtime snapshot inclusion, but log (20) does not establish that specific cause; identify existing finished originals before recovery, never regenerate to resolve ambiguity.
