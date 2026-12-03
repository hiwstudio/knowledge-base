---
title: FlowDeck character consistency needs explicit reference roles and face-sized shots
tags: character-consistency, flowdeck, hiw, image-quality, prompting
project: Human Is Weird
agent: codex
confidence: high
created: 2026-10-02
updated: 2026-10-04
---

For HIW FlowDeck work, don't solve character drift by making prompts longer. The current extension reattaches local image files and prompt text; it does not invoke Google Flow's reusable named Character assets. Declare each reference's role/order in the prompt, preserve canonical identity sheets as the appearance authority, keep face-critical shots to one or two named characters in medium framing, and run a two-image checkpoint before a large batch. Avoid triptychs or overhead crops for identity beats. If raw-reference tests still drift, manually test native Flow Characters before adding support to the extension. Prompting reduces risk but cannot guarantee identical first-pass output; use a keep/revise gate.

## Update 2026-10-03 (codex)

For a targeted HIW portrait correction, distinguish an approved edit base from a feature-only donor reference. The user approved r02's overall Mara design but explicitly preferred r01's longer nose, reversing the earlier smaller-nose refinement.
Preserve the approved base and supply the previous portrait as nose-only authority; do not re-describe the entire character or add the older native Character as a competing appearance reference. State unchanged features explicitly and preserve prior versions.
The nose-only job 03c uses ordered references [r02 base, r01 nose donor], unique r03 output names and reviewAfter. Schema validation confirms both files exist; this prepares a controlled edit but does not guarantee pixel-identical preservation or create a named native Character automatically.

## Update 2026-10-04 (codex)

What: Theo's controlled expression pair preserved identity 2/2 but passed the full brief 0/2: both added a pink tongue inside the requested small open mouth despite a no-tongue constraint.
Why: Identity consistency and local prompt compliance are separate gates; a strong match is not proof that every requested edit was obeyed.
Use when: Reviewing reference-conditioned HIW image pairs. Score both identity and full brief; retain the original native Character as identity authority, and use the best derived frame only as a layout/edit target for one local correction.
Evidence: C2 production/expression-review-r01.json records visual review and hashes for both 1376x768 files; 03-theo-expression-pair-r02.json replaces the mouth interior with uninterrupted near-black fill while preserving the contour. Revision is prepared, not generated. Wider/body consistency and cold-run reliability remain unverified.

## Update 2026-10-04 (codex)

What: Theo expression correction r02 achieved identity preservation 2/2 but full-brief compliance only 1/2. Image 02 removes the tongue and preserves the small mouth/brows; 01 retains the tongue and exaggerates both mouth and brows.
Why: Even a mouth-only edit can change adjacent expression features. Best-of-two selection supplies a usable frame but must not be reported as reliable first-pass generation.
Use when: Advancing HIW controlled consistency tests: record both candidates, preserve failed originals, distinguish identity from edit compliance, and let one passing candidate advance only to one isolated checkpoint, not an episode batch.
Evidence: C2 production/expression-review-r02.json records visual findings and both hashes. Coverage r01 uses r02-02 solely as expression/layout target while original saved native Theo remains identity authority; wider output is prepared, not generated.

## Update 2026-10-04 (codex)

What: Theo coverage r01 preserved recognizable identity in both alternatives but achieved wider framing only in 02; 01 retained the close character crop while expanding background detail. 02 exposed partial hands despite the requested hands-outside-crop condition, so full-brief success was 0/2.
Why: Camera coverage, recognizable identity and crop exclusions need separate QC gates. More room detail is not evidence that the subject was actually reframed.
Use when: Reviewing HIW wider-view edits. Compare subject scale and visible torso, not background complexity; describe the lower frame boundary concretely (across sleeve forearms above wrist cuffs), and use a bounded correction rather than unlimited blind reruns.
Evidence: C2 production/coverage-review-r01.json records findings and hashes. Coverage r02 is a prepared upper-waist crop correction using wider 02 as edit/layout target and original native Theo as identity authority; it has not been generated. No complete body design or first-attempt reliability is established.

## Update 2026-10-04 (codex)

What: Theo coverage r02 achieved practical no-hands torso composition 2/2, but neither output was a strict uniform camera crop: sleeves/torso were redrawn while kitchen lines remained approximately positioned. Image 02 was the closer scene candidate.
Why: Composition usability and exact edit fidelity are separate. Keep/revise decisions must acknowledge local redraws rather than call every usable image a perfect prompt pass.
Use when: Closing a bounded HIW consistency test. Preserve original identity, record both practical and strict gates, stop repeated crop-only generation, and recommend exact framing in deterministic assembly where source coverage allows.
Evidence: C2 production/coverage-review-r02.json and readiness-report.md record visual findings, hashes, selected scene scope and limits; activeJob is null. A supervised small 16:9 story pilot is recommended, not unattended episode production. No new image job, crop implementation or video render was created.
