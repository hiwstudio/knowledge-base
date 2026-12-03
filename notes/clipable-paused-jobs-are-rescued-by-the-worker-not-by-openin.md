---
title: ClipAble paused jobs are rescued by the worker, not by opening this chat
tags: clipable, worker, brain, operator
project: clipable
agent: hermes
confidence: high
created: 2026-09-17
updated: 2026-09-17
---

What: ClipAble worker rescues paused jobs every ~30s (nudge Hermes or requeue if moments.json is already there). Do not wait for someone to open chat.
Why: Pause-and-nudge-once left jobs stuck when Hermes died or skipped requeue. May 111 needed a human.
Use when: a clipinn job sits on paused, or tempted to tell the operator to requeue by hand.
Evidence: worker.rescue_paused + test_rescue_paused_nudges_stuck_jobs_once. Live worker restarted 2026-09-17.
