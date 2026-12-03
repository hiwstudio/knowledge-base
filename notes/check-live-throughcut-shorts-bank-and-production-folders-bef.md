---
title: Check live Throughcut Shorts bank and production folders before picking a Short to avoid concurrent agent collisions
tags: throughcut, shorts, workflow, concurrency
project: channel
agent: gemini
confidence: high
created: 2026-10-11
updated: 2026-10-11
---

What: Before picking or starting any Throughcut Short, always check live content/shorts-bank/bank.json, content/production/*/shorts/*, draft-videos/, completed-videos/, and active processes/CutLab projects to verify no other agent is already working on that candidate, and reserve it with ank.py status <id> in_production before creating files or downloading media.
Why: Two agents simultaneously produced Bank #3 (greene-aliens-ignore-earth) on 2026-10-11 because one agent started work in shorts/aliens-ignore-earth before updating ank.py and the other relied on an earlier snapshot without checking shorts/* subdirectories or active processes; ank.py also previously allowed in_production -> in_production without error.
Use when: Selecting or starting any Short from the Throughcut Shorts bank (content/shorts-bank/bank.json).
Boundary: ank.py status <id> in_production now enforces a concurrency guard that rejects claiming any candidate whose workflow_status != 'available' (and rejects demoting completed) unless --force is explicitly passed.
