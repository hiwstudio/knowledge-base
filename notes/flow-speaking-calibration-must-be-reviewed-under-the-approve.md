---
title: Flow speaking calibration must be reviewed under the approved voice rather than its generated voice
tags: dialogue, flow, hiw, lip-sync, qc
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-11
---

What: Still-plus-text I2V speech must be reviewed under the actual approved external performance, not only its generated voice. Build unchanged-picture A/B previews with generated sound muted and identical approved-audio excerpts.
Why: Correct words and roughly similar durations do not establish corresponding mouth shapes or internal timing. ASR boundaries are estimates; attractive stills are not synchronous playback evidence.
Use when: Testing generated speaking shots before releasing a full dialogue batch. Preserve original takes, audio speed and picture offsets in a receipt; compare eligible outputs only.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/speaking-review-r01/findings.md and preview-receipt.json, 2026-10-10. Two Alex clips both transcribed correctly; their review tracks decode identically, using the exact 230000-sample S05 excerpt plus silence. Owner playback approval remained separate from frame and transcript checks.

## Update 2026-10-10 (codex)

What: Owner accepted Alex candidate 04 under the approved external voice on 2026-10-10, with picture/audio speed 1 and zero picture offset. Pin exact source and review hashes so accepted timing is not silently changed.
Why: A successful bounded shot can be reused without claiming general native audio-conditioning capability or clearing other speech performances.
Use when: Advancing from one accepted speaking test to the other character; retain a separate approved-voice test and review the adjacent exchange in sequence.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/alex-speaking-owner-approval-r01.json records the owner's exact yes it does reply and the accepted A02/S05 preview; other dialogue, publishing and licensing remain outside that approval.

## Update 2026-10-10 (codex)

What: Determine a generated speaking clip's usable source handle from returned performance evidence, not the prompt's requested onset. A constant picture trim moves all phrases equally and cannot repair a different internal sentence pause.
Why: Two Leah takes from the same prompt said the same words, but their question onsets differed by about 0.22s in local ASR and visible articulation. Total duration and transcript alone conceal that rhythm difference.
Use when: Selecting x2 dialogue candidates for an approved external voice. Inspect per-phrase mouth frames, retain speech speed, and review the adjacent conversational turn under the real audio before approval.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/leah-speaking-review-r01/findings.md and exchange-preview-receipt.json. The working 07 preview trims nine source frames, preserves the approved voice clock, and matches all20 encoded words. Owner audiovisual approval was still a separate gate, not inferred from these checks.

## Update 2026-10-10 (codex)

What: When an owner accepts a sequential approved-voice dialogue preview, pin both exact source frame ranges and the preview hash, then retain those shots instead of regenerating them for the full film.
Why: Approval belongs to that actual performance and edit, not every future line or a universal audio-conditioned generation capability. Changing the selected trim silently invalidates the reviewed evidence.
Use when: Advancing from a successful two-character calibration into remaining scene references and motion; preserve line-specific audiovisual gates for other words and camera views.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/exchange-owner-approval-r01.json records the owner's yes to Alex 04 then Leah 07, source ranges [0,115) and [9,71) at 24fps, speed 1, with the unchanged approved voice clock. Exact file hashes were rechecked before the next image handoff.

## Update 2026-10-11 (codex)

What: Guide generated speaking footage with phrase-level lexical events, not the full edited cue duration as continuous talking time.
Why: An approved cue can include a preparatory hold and internal silence. Pilot A01 spans 5.5 seconds but its first estimated lexical word follows about 0.87 seconds after cue entry; speaking immediately for 5.5 seconds would lose the approved rhythm.
Use when: Writing I2V dialogue prompts under an existing locked voice edit. Translate approximate word/phrase events into a source-handle guide, then measure actual returned articulation. Do not certify provider timestamps as phoneme truth or stretch the approved audio to make the prompt appear accurate.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/audio/review-r02/timing-map-r02.json and production/remaining-motion-contract-r01.md, 2026-10-11. S02 needs 147 usable frames at 24fps plus handles, so the generation brief requests eight seconds, not six. The motion has not yet returned; these are production constraints, not a claimed sync result.

## Update 2026-10-11 (codex)

What: First-word ASR boundaries and estimated word ends can include silence or understate a complete phrase; do not lock Flow speaking prompts from lexical timestamps alone.
Why: Returned native speech has its own cadence, and even a correct transcript can have incorrect onset/internal-pause estimates. Constant trims cannot repair different phrase lengths and pauses.
Use when: Building still-plus-text speaking shots under a separately approved voice. Check waveform phrase regions, consecutive mouth frames and continuous approved-voice previews; threshold silence alone is not phoneme alignment.
Evidence: social-confidence-pilot-01 production/remaining-motion-review-r01/findings.md. At -35dB/0.12s, S02 approved phrase region about0.930–3.136s versus native01 1.465–2.771s; approved gap0.277s versus native gap1.523s. S07 both takes repeat later and first utterance has wrong internal rhythm.
Response: Keep approved voices/S05/S06 unchanged, propose only S01/S02/S07 targeted repair at x2. Updated timing prompts remain an experiment, not audio conditioning or a synchronization guarantee; stop blind prompt-only retries after a failed repair pair.

## Update 2026-10-11 (codex)

What: A bounded repair can remove repeated dialogue without proving exact speech fit; inspect visible articulation plus acoustic phrase regions and judge the complete edit under unchanged approved voices.
Why: S07 repaired pairs spoke once, while S02 still had a different internal gap. A settled silent tail can salvage an opening only as an explicit editorial alternative, not claimed prompt compliance.
Use when: Selecting repaired x2 Flow footage. Measure each returned file again: all six repair files were360x640 despite earlier704x1280 sources. Recover HD downloads of the same accepted generations, not automatic regeneration or an upscale claimed as detail.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/targeted-motion-review-r02/findings.md and picture-review-r01/edit-and-review-receipt.json. Diagnostic867-frame edit preserves all approved PCM; ASR matches75 whitespace words/78 alphabetic tokens. Owner sync acceptance and release QC remain separate.
