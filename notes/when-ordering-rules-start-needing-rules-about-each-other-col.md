---
title: When ordering rules start needing rules about each other, collapse them into one weighted score — the composition becomes arithmetic instead of call order
tags: architecture, ranking, refactoring, b-roll, sourcing, mixfix
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-10
updated: 2026-08-10
---

What: MixFix B-roll candidate ordering grew four separate rules, each a stable partition applied
in sequence: prefer_position (body vs tail), prefer_archive (right event first), prefer_shallow
(drop deep offsets), plus the ranker's own lexical score.

The smell that says "collapse this": every NEW rule needed a hand-written rule about how it
composed with the existing ones.
  - prefer_position and prefer_archive only worked because both were stable AND applied in the
    order position-then-archive. Reversed, a body window from the WRONG fight outranked a tail
    window from the right one.
  - prefer_shallow silently undid prefer_position, because in a long archive the body IS deep —
    61% of a 3427s full fight is 35 minutes in, past the depth cutoff. It had to be passed
    `moment` so it could ask "would dropping these leave only positionally wrong windows?".

That is a ranking function pretending to be a pipeline of filters. Fix: one candidate_score with
weights that encode the priority explicitly.

    ARCHIVE_WEIGHT  = 100   right EVENT
    POSITION_WEIGHT =  10   right PART of that event
    DEPTH_WEIGHT    =   1   fetchable
    lexical (cosine, <1)    final tie-break

The gaps are the point: no accumulation of weaker signals can outrank a stronger one, so the
dominance order is one visible fact rather than an emergent property of call order. Verified by
replaying the real candidate lists — identical outcome to the partition stack.

Two design notes that made it work:
  - A filter became a preference. The old prefer_shallow DROPPED candidates; depth_score just
    decays (min(1, DEEP_OFFSET/offset)). Nothing is ever dropped, so a scene with only deep
    windows still gets them, and "slow but correct beats fast but wrong" falls out of the
    weights instead of needing a special case.
  - Unknown data scores neutral (1.0), never penalised — a candidate with no duration must not
    be demoted on a guess.

Result: 3 call sites -> 1, the interaction special-cases deleted, and the tests changed from
"this partition puts X before Y" to "this weight class dominates that one", which is the
property actually wanted.

Use when: any ranking built from successive filter/sort passes, especially when a new rule
starts requiring knowledge of an older one. In a pipeline, ask whether the passes are really
weighted signals over one candidate set.

Evidence: mixfix-engine mixfix/pipeline.py candidate_score/order_candidates, SOURCING.md
"How the signals combine", tests/test_sourcing.py dominance-order tests, 118 tests pass.
