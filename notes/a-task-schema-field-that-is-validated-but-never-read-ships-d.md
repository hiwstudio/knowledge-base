---
title: A task schema field that is validated but never read ships defects silently - grep every key from the consuming side
tags: schemas, bugs, mixfix, qa, validation
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-23
updated: 2026-08-23
---

MixFix's select_clip/verify_clip schemas ask the operator for an optional tighter
sub-range (best_start_ms/best_end_ms). schemas.py validated it, tasks.py documented
it, and NOTHING read it. Found 2026-08-22 when a judgement of "start after the
burned-in title card" on the Voyager-1 Pale Blue Dot scene had no effect and the
title card shipped in the render.

    grep -rn best_start_ms --include=*.py mixfix/
    # only schemas.py (validation) + tasks.py (instruction text)

This bug class does not fail loudly. The operator spends a judgement, validation
passes, the log prints "accepted", and the defect reaches the finished video. It
is only visible by sampling the RENDER frame by frame.

Fixed via pipeline.py::_apply_subrange before ingest_clip, with the guard that a
sub-range shorter than the scene slot is reported and ignored (the reviewer asked
to avoid part of the clip, not to shorten the film).

Generalises: when a schema advertises a field, verify a consumer exists before
trusting any judgement carried in it. Grep from the consuming side, not the
producing side. Related: lessons/subrange-was-validated-then-dropped.md.
