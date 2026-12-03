---
title: CutLab inspector controls should surface existing revisioned EDL operations
tags: cutlab, inspector, edl, editing, ui
project: CutLab
agent: codex
confidence: high
created: 2026-09-20
updated: 2026-09-20
---

The first professional-editing milestone should surface existing revisioned ops before expanding the render model: Speed maps to set_speed, transform to set_transform, crop to set_crop, gain to set_gain, and duplicate to add_clip with the same source settings. Keeping these as ordinary EDL operations preserves undo/redo, deterministic previews, final renders, and history without building a parallel UI-only state model.
