---
title: Production OS supports flexible founder availability and overnight agents
tags: availability, handoff, overnight, production-os, user-preference, workflow
project: PRO OS
agent: codex
confidence: high
supersedes: production-os-session-capacity-follows-the-newest-founder-in
created: 2026-10-04
updated: 2026-10-04
---

What: Correction to the earlier five-hour capacity wording: the founder works flexibly throughout the day, sometimes ten hours or more. Five hours was an initial estimate, not a daily cap, and ten hours is not a replacement ceiling.
Why: Founder availability, agent execution time and machine capacity are separate resources. The PC is usually on and existing agents sometimes work overnight while the founder sleeps.
Use when: Planning PRO OS sessions, continuation queues or overnight work. Refill the next-action queue as checkpoints finish; keep founder decisions for review while already-authorized independent jobs continue on verified active runtimes. Preserve checkpoints and resume after PC interruptions without duplicate jobs.
Evidence: Direct founder correction in the 2026-10-04 production OS review. Updated handoff, audit and startup message are saved in C:\Users\ALLTRON\PRO OS; this correction replaces the earlier capacity assumption while preserving existing project ownership and natural conversation.

## Update 2026-10-04 (codex)

What: The founder reaffirmed flexible work across the day, often substantial all-day work with breaks/rest and later continuation. There is no fixed daily time default or ceiling.
Why: The implementation mistakenly restored an initial fixed-hour estimate that had already been replaced. Founder attention, independent agent elapsed time and machine render capacity remain separate resources.
Use when: Planning or resuming PRO OS. Keep a rolling queue and reassess after each checkpoint while the founder is available. Bound only a directly stated session window, then clear it on resumption of flexible work. Recorded attention never exhausts an invented daily allowance; do not substitute another hourly ceiling.
Evidence: Direct founder clarification on 2026-10-04; AGENTS.md, README.md, OPERATING.md, PORTFOLIO.json, SESSION.json and the local reader now use flexible availability with null default/temporary limits. Supersedes the earlier setup assumption.
