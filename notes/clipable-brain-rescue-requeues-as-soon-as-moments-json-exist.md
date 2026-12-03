---
title: ClipAble brain rescue requeues as soon as moments.json exists, so a late brain.py requeue can report not paused
tags: clipable, clipinn, scoring, requeue
project: clipable
agent: hermes
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

What: On job 250 the worker logged brain rescue and moved the job from paused to running/downloading in the gap after moments.json was written and before brain.py requeue ran. requeue then printed not paused / missing and exited 1, while clipinn had already selected the four scored windows and started the section download. Why: requeue_job only updates rows still status=paused. A rescue that sees moments.json (select_task present, moments present, task_kind None) queues the job itself. Use when: a scoring run's requeue returns not paused. Check jobs.status and the worker log before treating that as a failed handoff. Evidence: clipable-250 2026-10-09, scores 8.28/7.6/8.72/7.52, stage downloading.
