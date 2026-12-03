---
title: FlowDeck must select Start generation explicitly and reject unsupported native Character jobs
tags: debugging, flowdeck, hiw, native-characters
project: Human Is Weird
agent: codex
confidence: high
created: 2026-10-02
updated: 2026-10-03
---

What: HIW FlowDeck failures came from clicking Clear prompt instead of Start generation: the editor's nearest ancestor exposed only its clear icon.
Fix: Match explicit generation controls only, fail visibly if unavailable, and test distant-submit and Clear-only layouts. Never infer success merely from an empty prompt.
Native route: Mara was created and saved directly in Flow. Native picker rows are labelled Mara Character and attachments Character ingredient image. Select exact native rows, verify the attachment type, and bind scene jobs to their Flow project.
Compatibility: Native jobs use schemaVersion 3 so older FlowDeck builds reject them instead of silently ignoring characters. FlowDeck 0.4.0 accepts older ordinary v2 jobs.
Evidence: Exported HIW actuator_debug logs showed click close, aria Clear prompt, tilesGrew false, then timeout. Native reference is saved at HIWstudio/longform-pilots/b4-conversation-rehearsal/images/mara-native-reference-v1.jpg. Schema, actuator regression and job validation checks pass; updated-extension live scene/download test remains pending because desktop browser control stopped on URL verification.

## Update 2026-10-02 (codex)

Evidence update: The fresh Downloads/flowdeck-log (1).json exported 2026-10-02T23:27:27.531Z reports the HIW native-Mara job done with 3/3 images completed. Each scene has native_character_attached Mara before the generation click and prompt_committed afterward. A first kitchen asset-picker timeout recovered on Resume. Native attachment worked in this run despite the visual drift; do not diagnose that drift as an omitted reference. Immediate actuator submitted/tilesGrew false fields are not final outcomes when later committed-image evidence exists.

## Update 2026-10-03 (codex)

What: FlowDeck 0.4.0 can falsely report a saved native Character missing because Flow renders Image rows before Character rows in its picker.
Why: openPicker only proved the picker was open, then native lookup tested the current rows immediately. Live UI showed Mara Character arrive after Image rows in the correct project.
Fix: FlowDeck 0.4.1 polls exact-name Character rows for up to 15 seconds before a missing error, rejects duplicate matches, and logs visible rows on lookup timeout. Regression tests cover immediate/delayed/wide/missing/duplicate and Mara versus Mara v2/Image decoys.
Evidence: 03 portrait job rerun log exported 2026-10-03T00:26:36.959Z confirms native_character_attached Mara, explicit generation click, prompt_committed images 1, and reference_review_pause. Preserved at HIWstudio/longform-pilots/b4-conversation-rehearsal/production/flowdeck-log-face-v2-r01.json.
Caveat: first retry after extension reload stopped at picker-opening timeout and recovered on Resume. This separate opening failure is not fixed by the Character-row wait; debugger infobar layout movement is a hypothesis, not yet proven. A completed image is not automatic visual approval.

## Update 2026-10-03 (codex)

What: Repeated first-attempt picker timeout followed by successful Resume is distinct from a missing saved Character. Both HIW portrait r01/r02 logs show this pattern.
Why: Actuator measured coordinates before TRUSTED_CLICK; worker attached debugger only while handling that click. The debugging banner can reflow the viewport after measurement. This is a code-order defect matching observed behavior, not yet an instrumented live geometry trace.
Fix: FlowDeck 0.4.2 uses input-free TRUSTED_PREPARE (Page.getLayoutMetrics) before target measurement. Fresh attach waits for 400ms stable viewport, bounded at 3s. Re-attach repeats preparation; generation remains a single click with no blind retry.
Evidence: test_cold_start reproduces failure with prepare calls removed, then passes cold/warm/re-attach and blocked/unstable no-input scenarios. test_trusted_prepare passes fresh/warm/detached/per-tab/blocked cases. Existing schema/actuator/native-character tests pass. Edge and Flow footer verified 0.4.2 loaded.
Boundary: No extra image was generated during deployment. Real cold first-attempt generation under 0.4.2 remains to be verified on the next approved job; do not promise every actuator failure is solved.
