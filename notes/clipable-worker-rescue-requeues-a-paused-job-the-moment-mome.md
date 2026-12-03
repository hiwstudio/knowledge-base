---
title: ClipAble worker rescue requeues a paused job the moment moments.json exists, so a later brain.py requeue reports not paused
tags: clipable, clipinn, scoring, operator, requeue
project: clipable
agent: hermes
confidence: high
created: 2026-10-08
updated: 2026-10-08
---

What: On job 242 the worker rescue loop called brain.nudge, saw no remaining select task because moments.json was already written, and requeued the job into downloading before the scoring brain's own brain.py requeue ran. That requeue then printed 'not paused / missing' and exited 1. Why: requeue_job only moves status=paused. Forcing a running job back to queued duplicates the download. Use when: scoring finishes and requeue says the job is not paused. Evidence: job 242, 2026-10-08, status running stage downloading after the failed requeue.
