---
title: Unique Flow download hashes do not establish distinct requested shot content
tags: flowdeck, hiw, qc, provenance, video
project: HIWstudio
agent: codex
confidence: high
created: 2026-10-14
updated: 2026-10-14
---

What: Life-figured-out-01 Job05 returned ten MP4s with ten distinct byte and decoded-picture hashes, but five showed off-target or visually repeated coverage under misleading shot filenames.
Why: Re-encoded or different saved copies can defeat exact hash deduplication; file numbering does not prove which prompt produced the picture. Whole-source SSIM0.9826–0.9876 plus reviewed action patterns supported near-repeat detection, not exact identity or extension-cause proof.
Use when: Reviewing FlowDeck returns. Match subject, action and actual seed first; use hashes for provenance and SSIM for diagnostic comparison. Preserve originals and do not regenerate a whole good batch based on count confusion.
Evidence: HIWstudio/studio-projects/life-figured-out-01/production/work-request-motion-review-r01.md; work-request-review-r01/technical-receipt.json; picture-comparisons.json; work-request-motion-selection-r01.json.
