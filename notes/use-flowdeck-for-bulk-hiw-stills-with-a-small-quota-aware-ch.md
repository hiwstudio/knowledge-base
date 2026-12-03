---
title: Use FlowDeck for bulk HIW stills, with a small quota-aware checkpoint batch
tags: hiw, flowdeck, codex, image-generation, quota
project: human-is-weird
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

For bulk HIW scene stills, FlowDeck is the preferred handoff when Codex image-generation headroom is low: author a schemaVersion 2 job from the final per-scene image prompts, attach the same named reference files per prompt, and save directly into the stick-hiw project's image folder. FlowDeck does not set Google Flow's visible model/aspect/output controls, and Google Flow's quota-wall behavior has not been fully validated, so run a small checkpoint batch first and stage the rest. Keep outputsPerPrompt aligned with the manually selected Flow UI count; for one final still per scene, use 1 and 16:9 for long-form.
