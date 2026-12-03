---
title: ClipAble moments.json on a paused job lets worker rescue requeue before brain.py requeue
tags: clipable, scoring, requeue, operator
project: clipable
agent: hermes
confidence: high
created: 2026-09-28
updated: 2026-09-28
---

What: If moments.json is written while the job is still paused, worker rescue calls nudge, task_kind is None, and requeue_job runs. The explicit brain.py requeue then prints not paused / missing because the worker already claimed it (status running, stage downloading). Why: rescue treats a paused job with moments.json as ready. Do not force it back to paused or restart the worker. Use when: scoring brain requeue returns not paused right after writing moments.json.
