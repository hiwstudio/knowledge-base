---
title: FlowDeck retry JSON must preserve top-level schemaVersion 2
tags: flowdeck, json, schema, mhidey
project: mhidey-empire-2026
agent: codex
confidence: high
created: 2026-09-27
updated: 2026-09-27
---

FlowDeck correction jobs must retain the top-level schemaVersion: 2 field from a known-good job. A job with only project and prompts fails at load time with "Validation failed: schemaVersion must be 2" even when prompt fields and references are otherwise correct. Build retries by preserving the complete top-level shape and validate against a previously accepted batch.
