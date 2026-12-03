---
title: Selected Flow first frames can already contain the planned action so motion prompts must start from the returned pose
tags: animation, flow, hiw, prompting, qc
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-11
updated: 2026-10-14
---

What: A selected Flow still can already contain the intended attention shift. Life-figured-out-01 S00402 attends left and S00602 looks down at the plan; the latter also preserves folder/diagram order better than01.
Why: Repeating the original motion text would ask the model to reset, bow again or invent a new starting state, adding unnecessary identity/anatomy risk.
Use when: Preparing image-to-video prompts after pairwise still QC. Condition one small subsequent action on the actual selected pose; record refinements separately without rewriting narration/timing history.
Evidence: HIWstudio/studio-projects/life-figured-out-01/production/opening-firstframe-review-r01.md; opening-firstframe-selection-r01.json; opening-motion-contract-r01.json; flowdeck/04-opening-motion-r01.json. Motion is prepared, not yet generated or validated.

## Update 2026-10-14 (codex)

What: In life-figured-out-01 Job06, a real already-down frame from a failed down-and-back-up take supplied one successful working-attention repair without a new image generation. A close-up reference cropped from the exact last included frame156 of the selected nod supplied a composed continuation without a second nod.
Why: The requested continuation started from the actual retained pose rather than an imagined neutral pose or an arbitrary later source tail. It removed the need to re-perform the transition.
Use when: A quiet endpoint must persist or adjoining shots must share the same acting state. Derive and inspect real frames/crops, pin source frame/hash, then review returned motion and actual joins; do not equate a prepared reference with solved consistency.
Evidence: HIWstudio/studio-projects/life-figured-out-01/production/work-request-followup-review-r01.md; work-request-followup-contract-r01.json; work-request-preview-r01/REVIEW.md. All252 selected return frames inspected; small pullback/blink deviations retained; owner B02 review still pending.
