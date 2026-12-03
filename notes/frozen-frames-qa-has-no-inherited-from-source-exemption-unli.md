---
title: frozen_frames QA has no inherited-from-source exemption, unlike black_frames - verify against the raw archive before treating a freeze as a defect
tags: mixfix, qa, render, frozen-frames, inherited-source, throughcut
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-31
updated: 2026-08-31
---

Found 2026-09-01 producing Throughcut's first video (Lex Fridman #497, Don Lincoln).

render_qa failed on frozen_frames: one 27.8s stretch. Traced with the exact QA command
(freezedetect=n=-60dB:d=12.0, matching mixfix/qa.py) to render-time 286.3-314.1s. Extracted
frames there: a static text slide ("The Vacuum Catastrophe" — a Lex Fridman-produced explainer
graphic). Confirmed genuine by extracting the SAME timestamp from the raw, unprocessed archive
file downloaded before any assembly/render processing touched it — the slide was already there.
It sits in a stretch with no planned cutaway, so render_fix correctly passed it through untouched.

THE GAP: qa.py's black_frames check has a baseline-comparison mechanism (compares against
input/source.mp4, records stretches as `inherited_from_source_s` and exempts them). frozen_frames
has no equivalent — any freeze in the ORIGINAL podcast footage (a still slide the source video's
own creators inserted, common in technical YouTube content) will always fail QA even though it is
correct, unmodified content. Same gap likely applies to a 0.8s black_frames finding that turned
out to be a transition cut INSIDE a sourced cutaway clip (Las Cumbres Observatory footage) rather
than the main podcast baseline — the exemption only checks the main source, not composited-in
cutaway assets.

WORKFLOW: before treating either failure as a real defect, extract frames at the exact reported
timestamp from (a) the render and (b) the raw source/cutaway asset, at the SAME position. If they
match, it's inherited, not introduced. Do not silently override QA — this required an explicit
user approval before manually marking the stage done (see [[when-an-agent-operates-a-content-engine-use-operator-mode-on]] for the broader operator-authority pattern).

FIX CANDIDATE for the engine itself (not done here): extend frozen_frames with the same
baseline-comparison exemption black_frames already has, and extend both to also check composited
cutaway-source files, not just the passthrough baseline.
