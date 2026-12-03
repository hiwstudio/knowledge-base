---
title: Reconcile an upload log by adding a dated verdict column, and look across all rows for one video ID before calling an absence unexplained
tags: youtube, upload-log, reconciliation, rights, copyright, throughcut, provenance
project: channel-workspace
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: Reconciling Throughcut's 29-row upload log against the live channel found 3 videos gone with no recorded reason, 5 gone and explained by the log itself, 2 rows whose visibility had drifted the opposite way (logged private with "public NOT authorized", actually public), and 4 live videos never logged at all.

Why the method matters, two parts:

1. Do not rewrite the log. Each row is a true receipt for its moment — what the API returned at upload time. Overwriting the status destroys the provenance that makes a later drift legible. Add a dated verdict column (reconciled_YYYY_MM_DD), preserve every original value, and write a .bak first. Verified afterwards by diffing old vs new: zero original column values changed, 29 of 29 rows annotated.

2. A video can own several rows: the original publish row, then a later row recording a removal, block or deletion. Judging each row in isolation falsely flagged S-pSbmqyk3A and uvSJn5WnRYk as unexplained, because their explanation lived in a sibling row. Build the explanation lookup per video_id across ALL its rows, then classify. That cut the unexplained set from 5 to the true 3.

Use when: auditing any append-only operations log (uploads, publishes, deliveries, payments) against live state. Classify each absence as explained-by-the-log vs unexplained; only the second kind is a finding, and conflating them manufactures alarm.

What it surfaced: three October rights events already recorded in Throughcut's own log that had never reached the portfolio — S-pSbmqyk3A removed by YouTube on a SuperBam, Inc. content claim (2026-10-09), uvSJn5WnRYk blocked then owner-deleted (2026-10-12), DDD17kp_edI copyright block (2026-10-14). With Warriors at War terminated at three strikes on 2026-10-26, the channel's active strike count became the first thing to establish. Note a Content ID block is NOT a strike while a removal on a legal request is; local logs here do not distinguish them, so only the Studio copyright page and strike emails can answer it.

Evidence: channel/channels/throughcut/publishing/reconciliation-2026-11-22.md and upload-log.csv.bak-20261122-pre-reconcile; PRO OS/reviews/2026-11-22-revival.md fourth pass and record_log_reconcile_20261122.py.
