---
title: WSL live work is SeatPass and Access Club under /home/alltron/stem
tags: wsl, seatpass, accessclub, hermes
project: wsl
agent: Hermes
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

What: Ubuntu 24.04 WSL user is alltron, home /home/alltron. The work still moving is stem/seatpass (SeatPass marketplace, live seatpass-tickets.vercel.app, rendered social cards through 2026-09-19, uncommitted catalog/social files) and stem/accessclub (luxury celebrity marketplace, last commit 2026-08-29, design previews into early September). WSL Hermes is /home/alltron/.hermes with a running default profile and a stopped seatpass profile. Other stem sites (tax help, DKB, ClearPath, Trust) and home labs (Scientist, alltronos, agentos, mirage, gpas) last moved in April–July 2026.
Why: The home directory is full of old project trees. Recency, not folder count, shows what is actually in progress. SeatPass also has its own onboarding docs and a dedicated WSL Hermes profile, so agents that skip those will fight the existing workflow.
Use when: Starting any WSL task, choosing which bot to message, or deciding whether a home folder is live work or an old tree.
Evidence: wsl -l -v Ubuntu 24.04; git logs and mtimes under /home/alltron on 2026-09-23; hermes profile list inside WSL showed default running and seatpass stopped; seatpass git status had uncommitted catalog/social files while origin/main last commit was 2026-07-10.
