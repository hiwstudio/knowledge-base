---
title: Picking the right archive does not pick the right minute: rank B-roll windows by position in the upload, because the words about an event are spoken in its post-event tail
tags: b-roll, sourcing, ranking, video-pipeline, mixfix, archive
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-09
updated: 2026-08-09
---

What: After archive-first fixed WHICH video B-roll came from (25% -> 90% archive composition,
wrong-event candidates eliminated), scenes still got wrong clips — from the correct upload.
Three separate scenes landed at 93%, 95% and 96.5% of their source's runtime.

Root cause, and it is the same bias one level down: a full-length upload is
entrances -> the event -> post-event interviews. The words a talking-head source uses ABOUT the
event are spoken in that TAIL, not over the action, where the audio is commentary. Windows are
ranked by transcript similarity, so an action scene matches the closing interview every time.

Proof from the data, not a hunch: an accepted window was 478.7s of a 512s upload (93.5%), and its
stored `matched_text` read "Floyd Money Mayweather. You were aggressive and trying and taking
adva..." — plainly interview speech. The good action windows sat at 36% and 59%.

Fix — two pure functions, both stable and non-destructive:
  window_fraction(cand)  -> clip_start / duration, or None when duration is unknown
  prefer_position(ranked, moment):
      moment "action"  -> windows before TAIL_FRACTION (0.80) first
      moment "talking" -> windows at/after it first
      moment "any"/absent, or unknown duration -> untouched (never penalise on a guess)

`moment` is an optional per-scene field on the plan schema (action|talking|any), because the
distinction cannot be inferred reliably from intent text and it is exactly the missing bit.

ORDER MATTERS: apply position FIRST, then archive. Both are stable, so the archive group keeps
its body-before-tail ordering internally while archive still dominates overall — the wrong EVENT
is worse than the wrong minute of the right one.

Verified by replaying the real candidate lists that produced the bug: scene_001's top two went
from 93.5%/96.7% to 61.0%/77.6%; an already-correct scene was left unchanged.

Generalises beyond boxing: any long upload of an event (match, concert, keynote, launch,
hearing) has this head/body/tail shape, and any pipeline ranking sub-windows by transcript
similarity will drift to the tail for action scenes.

Use when: ranking sub-windows inside a long source, in any B-roll pipeline (MixFix MIX/FIX/SPLIT,
CutLab, Viral Clip Engine).

Evidence: mixfix-engine SOURCING.md "Say whether the scene wants action or talking",
tests/test_sourcing.py (5 positional tests using the measured 512s/478.7s numbers), 118 tests pass.
