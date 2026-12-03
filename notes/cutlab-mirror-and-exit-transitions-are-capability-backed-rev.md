---
title: CutLab mirror and exit transitions are capability-backed revisioned edits
tags: cutlab, mirror, transition, render, edl
project: CutLab
agent: codex
confidence: high
created: 2026-09-21
updated: 2026-09-21
---

Mirror and clip-end transitions can remain capability-backed: use the generic effect operation for hflip and a dedicated set_transition_out operation that validates registered transition capabilities before the renderer compiles them.
