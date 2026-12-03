---
title: ClipAble band-legal windows with a long untranscribed hole fail duration_fit
tags: clipable, scoring, duration_fit, operator
project: clipable
agent: hermes
confidence: high
created: 2026-09-25
updated: 2026-09-25
---

What: A window inside the job length band still fails duration_fit when most of it is an untranscribed hole; reject it instead of keeping the celebrity lede to avoid an empty job. Why: duration_fit scores whether the clip earns its length, not whether the seconds sit in band. A 70s silence hole plus a buried line does not clear 6.5. Empty selection finishes done. Use when: ClipAble scoring and timing_map shows a multi-ten-second word gap inside the only candidates.
