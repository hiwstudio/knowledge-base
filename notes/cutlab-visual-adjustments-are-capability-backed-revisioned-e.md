---
title: CutLab visual adjustments are capability-backed revisioned effects
tags: cutlab, effects, qa, render, edl
project: CutLab
agent: codex
confidence: high
created: 2026-09-21
updated: 2026-09-21
---

CutLab visual adjustments belong in capability-backed EDL effects. A set_effect operation should upsert by capability id, validate numeric parameters, and be checked by an HTTP apply/undo round trip in addition to the renderer graph test.
