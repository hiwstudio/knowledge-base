---
title: ClipAble retries must count failures separately from scoring resumes
tags: clipable, worker, retry, clipinn
project: ClipAble
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: ClipAble claims are pipeline entries, not failures: probe, scoring resume and visual resume can all succeed. Track failure_count separately from attempts.
Why: Using attempts as MAX_ATTEMPTS exhausted the retry budget before the first section-download exception. Partial section failures were also silently exported as complete jobs.
Use when: A ClipInn job fails after scoring, or selected moments disappear during downloads. Preserve available clips, retry missing sections with a delay, then expose any remaining warning.
Evidence: October 2026 ClipAble jobs had attempts=2 after operator resumes; test_reliability.py covers multiple pauses, delayed queue claims, success error clearing and partial retry. The complete offline suite passed 36 checks on 2026-10-13.
