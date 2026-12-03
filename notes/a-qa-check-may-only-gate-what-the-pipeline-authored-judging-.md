---
title: A QA check may only gate what the pipeline authored - judging a passthrough mode's inherited audio fails every correct render
tags: qa, render, mixfix, audio, method, gating
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-27
updated: 2026-08-27
---

Found 2026-08-26 on MixFix ASSEMBLY's first end-to-end run. The render was
correct and QA failed it:

  QA silence: FAIL {'gaps_s': [2.443787, 2.205374]}

THE GAPS WERE THE SPEAKER'S. silencedetect placed them at 76.5s, 99.2s, 244.7s,
410.7s and 576.7s. Every one sits deep inside a single window; the cuts the
pipeline actually made are at 12.9s, 628.5s and 901.8s. Not one silence is at a
join. They are two comedians pausing.

The silence check exists for MIX, which generates its own narration - a gap there
is a missing VO chunk and a real defect. FIX, SPLIT and ASSEMBLY stream-copy the
source audio, so a pause in the source is not something the render did.

THE PATTERN WAS ALREADY IN THE CODE. stage_render_qa computes
`passthrough = self.mode != "mix"` and already uses it to skip the loudness check
and to baseline-compare black frames, with the comment "every registered mode
keeps the source audio untouched, so never judge its loudness". Silence has
exactly that property and was still being judged absolutely. Fixed by threading
`check_silence=not passthrough` the same way; the report keeps `judged: false`
so the measurement stays visible without failing the gate.

THE RULE, which generalises past this repo: before adding a QA check, ask which
stage PRODUCED the thing being measured. A check earns a veto only over output
the pipeline authored. Anything inherited from a source gets measured and
reported, never gated. Otherwise every passthrough mode fails on its own
material and the operator learns to ignore QA - worse than having no gate.

Corollary for diagnosis: when a QA check fails, locate the finding before
believing it. Here `ffmpeg -af silencedetect` on the render, compared against the
known join positions, turned "the render has dead air" into "the source has
pauses" in one command - and the fix went into the gate rather than the renderer.
