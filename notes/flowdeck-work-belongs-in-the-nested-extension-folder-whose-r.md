---
title: FlowDeck work belongs in the nested extension folder, whose README supersedes the older top-level spec
tags: flowdeck, architecture, orientation
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-06
---

What: The FlowDeck workspace root is an orientation wrapper; the unpacked MV3 extension is in the nested flowdeck folder.
Why: The top-level architecture document is a pre-build spec, while flowdeck/README.md and manifest.json describe the current v0.6.3 implementation, including schema-4 Frames video.
Use when: Starting FlowDeck work; use the nested README and source as the implementation contract, and treat dated backups as historical snapshots.
Evidence: Read-only inspection of both docs, manifest.json, source tree, and backup names on 2026-10-06.
