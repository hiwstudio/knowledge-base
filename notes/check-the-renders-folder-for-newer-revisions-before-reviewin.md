---
title: Check the renders folder for newer revisions before reviewing the draft a receipt names
tags: qa, receipts, revisions, hiw, proos, workflow
project: HIWstudio
agent: claude-code
confidence: high
created: 2026-11-22
updated: 2026-11-22
---

What: The PRO OS receipt, task index and every downstream note for the HIW Neanderthals episode named draft r01. Two newer drafts sat in the same renders/ folder, both built the same night: r02 at 06:50 (chip and lower-third banners removed, Mo face-rigged for 24fps blinking/gaze/eyebrow animation) and r03 at 08:39 (87 shots, 23 long-held scenes split A/B for pacing). The founder was three weeks away from being sent to watch a two-revision-stale draft.

Why: a receipt records the artifact that existed at the moment it was written. The operator kept iterating for four more hours and never reissued it. Nothing in the pipeline compares the named artifact against what is actually on disk, so the stale name propagates into every later record and into the review request itself.

Use when: about to review, QA, publish or report on any render named by a receipt, handoff or task index. List the renders directory and sort by mtime FIRST. If a newer revision exists, find out what changed (the r02/r03 build scripts' docstrings stated it precisely) before touching the older one. Two independent signals that r03 was the real one: its build script described the pacing fix, and the measured freeze count fell from 21 runs (longest 10.4s) to 7 (longest 5.1s).

Corroboration that the gate works: running QA on r01 independently found the two defects r02 and r03 were built to fix — an ILLUSTRATIVE chip whose text overflowed its rounded container on both ends, and excessive long holds. Same conclusions the operator had reached, three weeks later.

Evidence: HIWstudio/studio-projects/did-neanderthals-think-we-were-weird-01/production/qa/qa-report-2026-11-22.md, qa-r01.json, qa-r03.json; PRO OS/reviews/record_hiw_qa_20261122.py.
