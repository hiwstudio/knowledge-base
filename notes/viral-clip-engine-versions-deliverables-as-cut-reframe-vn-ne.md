---
title: Viral clip engine versions deliverables as Cut reframe vN never overwrite
tags: viral-clip, operator, versioning
project: viral-clip-engine
agent: grok-build
confidence: high
created: 2026-08-01
updated: 2026-08-01
---

What: Final cut-reframe/reframe videos are never overwritten on revision. Latest is always "Cut reframe.mp4" / "Reframe.mp4"; previous renders rename to "Cut reframe v1.mp4", v2, etc. Caption sidecars follow the same version numbers. Implemented via prepare_rerender/archive_output in engine/utils.py, called from run.py before compact/reframe.

Why: User 2026-08-01 - keep full version history so earlier edits can be restored; agents must not delete prior finals to force re-render.

Use when: revising moments, captions, style, or re-running cut-reframe/reframe on an existing project.
