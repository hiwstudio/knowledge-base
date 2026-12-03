---
title: FlowDeck x2 identity selection uses one-prompt checkpoints rather than x1 reference chaining
tags: flowdeck, hiw, character-consistency, workflow
project: Human Is Weird
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

FlowDeck 0.4.2 supports project.outputsPerPrompt=2 for saving two distinct images, but its referenceOutputId/referencesFrom chain requires x1; reviewAfter=true also requires a referenceOutputId. For best-of-two identity selection, use one prompt per x2 job, with no reference chaining or reviewAfter. The job ends after saving both outputs; manually approve exactly one image, then promote that exact image to a native Flow Character in the verified new project. Later x2 scene checkpoints use characters plus actual flowProjectId, not both seed alternatives as competing identity masters. Flow's visible model, aspect ratio and x2 settings still need to match manually; JSON does not set them. Inspect and record both alternatives so selecting the best does not hide drift. Verified seed fixture and existing schema tests pass; no live generation claimed.
