---
title: A streak guard whose counter never resets on success latches off and stalls the whole run - test the call site, not just the predicate
tags: bugs, guards, testing, mixfix, sourcing, measurement
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-20
updated: 2026-08-20
---

Found on the voyager-1 MIX production run (2026-08-20).

MixFix's research_extract protects a degraded link: a lone fetch timeout burns
that candidate, but a STREAK of them means the link is at fault, so candidates
are kept rather than shredded. `burn_candidate(err, streak)` implements this and
is correct.

The caller was not. `consecutive_timeouts` was initialised once per stage call,
incremented on every timeout, and NEVER reset on a successful fetch. So it
counted cumulative timeouts. Once the 3rd timeout landed anywhere in the run,
burn_candidate returned False for every subsequent scene, forever: each reported
"link looks down, candidate kept" and never advanced to its next candidate.

Measured effect: 1 accepted scene out of 23, on a link that was demonstrably
downloading segments before and after.

Fix is one line - reset the counter immediately after extract_section() returns,
because a completed fetch proves the link is alive.

WHY THE TESTS MISSED IT: a unit test on burn_candidate existed and passed
throughout. It tests a PURE FUNCTION that was always right; the bug lived in the
caller's bookkeeping of the argument it passes. A predicate and its call-site
state are two separate things to test.

The regression test needs several scenes in ONE stage call: build the streak,
clear it with a success, time out again, assert the next candidate is still
burned. Gotcha: the fake must be flaky from the FIRST sweep - candidates are
seeded and fetched in the same pass, so patching afterwards finds every scene
already staged and the bug never fires. Verify it fails with the fix reverted.

GENERAL RULE: any counter named consecutive_*/streak/in_a_row needs a reset on
the success path, and its test must exercise failure -> success -> failure. A
guard that only ratchets one way eventually disables the system it protects.
