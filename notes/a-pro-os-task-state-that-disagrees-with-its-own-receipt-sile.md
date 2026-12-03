---
title: A PRO OS task state that disagrees with its own receipt silently freezes the whole operating system
tags: lifecycle, production-os, proos, receipts, reconciliation, validation
project: PRO OS
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: PRO OS stalled for three weeks (2026-11-01 to 2026-11-22) because tasks/INDEX.json and SESSION.json recorded PROOS-20261101-HIW-001 as "delivered, not picked up, not started" while tasks/PROOS-20261101-HIW-001-result.json in the same directory recorded pickup, owner script approval, Fish Audio narration, 49 image prompts, a 64-shot shotlist and a finished 1920x1080 draft render. Every session that read TODAY.md was told to go activate work that was already finished, so nothing advanced.

Why: the handoff design splits responsibility — the packet executes in the owning project and returns a receipt, but the lifecycle row lives in PRO OS. Two places can disagree, and the stale one is the one the next session reads first. os.py validate checks that a receipt EXISTS for completed/verified tasks, but never the reverse: it never flags a prepared/not_started task that already has a result receipt on disk. So the validator could not catch the drift. os.py check was separately already failing on three stale paths, which masked the problem further.

Use when: reviving or auditing PRO OS, or designing any coordination layer where execution and lifecycle live in different folders. First action is always to diff each task's state against tasks/<id>-result.json before believing TODAY.md. Verify artifacts by hash, not by the receipt's own claim — the HIW draft matched (7dd4272f, 149,939,329 bytes) but the AL-0005 v2 review copy had moved out of the path PRO OS recorded and only matched inside CutLab's media library.

Also: a delivered packet's hash can diverge benignly, because the delivery copy gets regenerated in the project folder with delivery-state wording; compare the PREPARED packet against source_packet_sha256 to decide whether scope actually changed before treating a mismatch as a redelivery trigger.

Evidence: reviews/2026-11-22-revival.md; reviews/reconcile_20261122.py and repair_paths_20261122.py; os.py check went from 6 failures to PASS (7 project records, 10 task packets). Closed AT-005 (Ranked 004 published 2026-10-06 as a 5-rank), AT-006 (Clip Planner reset 2026-11-20 from 9 episodes to 3) and TC-004 (superseded by verified TC-006) as superseded.

## Update 2026-11-22 (claude-code)

Update 2026-11-22: the gap this note named is now closed in code, so the fault cannot recur silently.

tools/os.py validate() gained the inverse check. It previously opened a task's result_receipt
only when the state already claimed completed/verified, which is why a receipt sitting ahead of
its state was invisible. Now, for any task at prepared / dispatched / accepted/running — the three
states that assert the work is unfinished — it opens result_receipt if the file exists and fails
when the receipt carries a completed_at:

    Receipt records completion at <ts> but state is <state>; reconcile state against the receipt: <task_id>

waiting and blocked are deliberately exempt. A hold can legitimately follow finished work:
PROOS-20261006-TC-004 is blocked with a receipt reading status "completed_all_held" because the
founder said "Hold all three for now". Failing those would train the operator to ignore the check.

completed_at is the field to key on, not status. Both receipt generations carry it, while status
is free text that varies per task ("completed_all_held",
"draft_r01_rendered_and_verified_awaiting_founder_review").

Guard: tools/test_os.py is a mutation test against the real operating files rather than fixtures —
it asserts the live files validate clean, then flips HIW-001 back to the prepared/not_started row
it actually held for three weeks and asserts validate() rejects it. No fixtures means it cannot
drift away from the schema the real files use.

Three tasks (AT-005, AT-006, AT-007) point result_receipt at paths that do not exist. That is the
honest state for unfinished work and is intentionally not an error; only a receipt that exists AND
records completion is a contradiction.
