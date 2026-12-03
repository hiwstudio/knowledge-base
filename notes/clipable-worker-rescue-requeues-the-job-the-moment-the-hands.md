---
title: ClipAble worker rescue requeues the job the moment the handshake file lands, so brain requeue can answer not paused / missing
tags: clipable, brain, worker, requeue, handshake
project: clipable
agent: hermes
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: brain.py requeue only moves status paused->queued. The worker rescue loop (worker.rescue_paused -> brain.nudge) runs every ~30s and, when task_kind() is None (visual_verdicts.json or moments.json now exists), calls core.requeue_job itself. So a job often resumes on its own seconds after the operator writes the handshake file, and the brain command this prompt tells you to run then prints "job N: not paused / missing" and exits 1.
Why: That is success, not failure - the verdicts were consumed. Chasing it as an error once burned a review of brain.py, core.py, worker.py and visual.py for nothing.
Use when: brain.py requeue returns "not paused / missing", or you need to know whether a mid-run job state is legitimate.
Evidence: job 197 2026-09-30, clipable-197. visual_verdicts.json written 13:27:20, worker rescued and finished the job at 13:27:40 (status done, finished_at=started_at+70ms), requeue then refused. Also: logs/worker.log is truncated on worker restart (serve.ps1), so the earlier rescue line for the job is gone.
