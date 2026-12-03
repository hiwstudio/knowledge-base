---
title: HIW Flow video shots use x2 for pairwise selection without bypassing identity QC
tags: flowdeck, hiw, qc, user-preference, video
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-08
updated: 2026-10-11
---

What: HIW owner explicitly wants Flow video scenes generated at x2, then both candidates compared before selecting one per shot.
Why: Pairwise choice catches generation-specific faults; it does not guarantee either candidate passes identity QC.
Use when: Preparing owner-run FlowDeck Video jobs for HIW. Set x2 in Flow itself; the JSON does not override its output count.
Evidence: Owner corrected x1 to x2 in this chat. The Good Mug batch returned fourteen clips for seven prompts; alternatives exposed enlarged eyes and an unwanted preliminary mug lift. Both ending candidates still drifted, requiring a targeted repair rather than automatic approval.

## Update 2026-10-09 (codex)

What: Good Mug choice-performance calibration returned five distinct, fully decodable six-second MP4s for a requested x2 job. Two show unrelated optical apparatus; the owner confirmed a FlowDeck mix-up. Exact submission bindings were not verified without a run log.
Why: File count, successful decode, filenames and distinct byte hashes do not establish correct creative content or prompt ownership. The three Theo files also varied from the intended attention-pause-lift-hold: return motion, sip-like tilt, or mouth-level endpoint.
Use when: Reviewing returned x2 Flow assets. Check subject and action before selecting; keep provenance uncertainty separate from the owner's performance judgement. A promising non-matching action can be reviewed as a creative alternative, not declared a contract pass. Keep the approved edit unchanged until selected.
Evidence: C:/Users/ALLTRON/HIWstudio/longform-pilots/d1-the-good-mug/production/calibration-choice-r01/qc-report.md ; calibration-choice-r01/source-audit.json. All Theo frames inspected at reduced resolution; normal-speed owner review remains separate.

## Update 2026-10-11 (codex)

What: Pairwise selection must check staging as well as identity: two face-correct images can both fail the scene if the person is not visibly addressing the intended partner.
Why: A front-face preservation request can compete with deeper-room blocking. In the social-confidence pilot both panel images faced Alex outward with evaluators behind his back; correct cast count and clothing did not make the interview readable.
Use when: Reviewing reference-led multi-character scenes. Keep passing shots, reject both failed layouts, and simplify the failed view to a motivated over-shoulder angle using an accepted character/environment reference. The repair remains unproven until it returns.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/remaining-first-frame-selection-r01.md and JSON record all twelve originals, five byte-identical selected references and both rejected S03 layouts on 2026-10-11. Job 06 is a targeted two-option staging repair, not a full batch rerun or a claimed success.

## Update 2026-10-11 (codex)

What: A targeted change from front-face staging to over-shoulder coverage made both failed-panel replacements spatially readable; select by story relationship and continuity, not literal obedience to every prop constraint.
Why: The rear curls/ear/cream-shoulder silhouette identifies Alex while freeing the frame to show three evaluators addressing him. Candidate 01 also matched the cool audition backdrop more closely than 02's hard room corner.
Use when: Both reference-led x2 candidates have the right characters but wrong blocking. Preserve passing shots, simplify only the failed camera relationship, and document harmless static set-dressing variance rather than ordering another unnecessary full rerun.
Evidence: HIWstudio/studio-projects/social-confidence-pilot-01/production/panel-repair-selection-r02.json and md, 2026-10-11. Both originals decoded; selected 01 hash ed0fae841123d55cf9b45de2801440440dc03bddb4184769a1592ae84df6b92c is copied byte-identically. This passes still staging only, not future motion or sync.
