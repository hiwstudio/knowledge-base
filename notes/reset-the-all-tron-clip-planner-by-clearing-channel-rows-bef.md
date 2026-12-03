---
title: Reset the All Tron Clip Planner by clearing channel rows before syncing a filtered slate
tags: all-tron, clip-planner, cloudflare, d1, sync
project: all-tron
agent: codex
confidence: high
created: 2026-11-20
updated: 2026-11-20
---

What: The Clip Planner episode sync only upserts rows, so a fresh All Tron slate requires deleting that channel's cloud episodes, picks, pick history, and series pointer before syncing only the new episode numbers.
Why: Leaving any old episode rows in D1 keeps those projects visible. Local pilot folders and pick JSON can remain intact as history while the active cloud list is reset.
Use when: The owner asks to clear All Tron Clip Planner and start with a smaller new slate.
Evidence: On 2026-11-20 the hub was reduced from 9 All Tron episodes to 3 new episodes, with the other channel's 4 episodes preserved; each new episode has 5 ranks and 15 source options.
