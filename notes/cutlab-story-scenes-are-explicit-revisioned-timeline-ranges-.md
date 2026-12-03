---
title: CutLab story scenes are explicit revisioned timeline ranges and scene moves keep Music tracks fixed
tags: cutlab, scenes, edl, editing
project: cutlab
agent: codex
confidence: high
created: 2026-09-13
updated: 2026-09-13
---

What: CutLab story scenes are explicit project timeline ranges saved in EDL revisions, separate from per-asset detected scenes.
Why: Asset cuts do not define a story. Existing projects can explicitly create initial scenes from video cuts; ordinary clip edits preserve the scene ranges. Reordering adjacent scenes partitions crossing footage, voice and captions so portions travel together; Music-role tracks stay fixed.
Use when: Extending CutLab scene editing, importing engine output or writing Director plans. Respect server track locks. Review approvals reset on contributing content/mix changes and undo restores them.
Evidence: docs/SPINE-IMPLEMENTATION.md, cutlab/edl/scenes.py and tests/test_spine.py (six passing contract tests, 2026-09-13).
