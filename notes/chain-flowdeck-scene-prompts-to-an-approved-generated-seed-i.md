---
title: Chain FlowDeck scene prompts to an approved generated seed image
tags: flowdeck, hiw, reference-images, image-generation, continuity
project: Human Is Weird
agent: codex
confidence: high
created: 2026-10-02
updated: 2026-10-02
---

For a FlowDeck single-job image-reference pilot, mark a one-output seed prompt with referenceOutputId and reviewAfter, then let later prompts name it in referencesFrom. Save the seed through Chrome Downloads to obtain a persisted absolute local path; dynamically upload/attach that path for each dependent prompt. Keep a human approval pause after the seed, and invalidate all downstream prompts when that seed changes. Flow-native named Characters remain a separate permanent integration.
