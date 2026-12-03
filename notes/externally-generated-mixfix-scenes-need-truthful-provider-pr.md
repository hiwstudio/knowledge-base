---
title: Externally generated MixFix scenes need truthful provider provenance and the engine montage contract
tags: all-tron, mixfix, imagegen, provenance, timeline
project: mixfix-engine
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: When externally generated stills fill MixFix scenes, use visual_type `generate` and ingest their montage through the engine library with truthful provider metadata.
Why: The normal generate stage can stamp its own default provider (for example, Google Flow) onto assets produced elsewhere. Direct library ingestion preserves accurate provenance while keeping MixFix's expected montage and timeline contracts.
Use when: An agent uses image_gen or another external provider to fill missing/weak scenes in a MixFix project. Keep the provider's original frames, update only the Timing Map asset layer, preserve prior source history, rebuild the timeline, then stop at the human approval gate.
Evidence: All Tron AL-0003 Bugatti W16, 2026-09-29: four generated scene montages were ingested with OpenAI image_gen provenance; timeline status showed 100% coverage, 0 ms gap, no weak scenes, and remained pending timeline_approval.
