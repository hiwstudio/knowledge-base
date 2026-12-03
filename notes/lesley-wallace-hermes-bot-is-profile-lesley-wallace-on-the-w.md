---
title: Lesley Wallace Hermes bot is profile lesley-wallace on the Windows tree
tags: hermes, lesley, ugc, profile
project: ugc
agent: hermes
confidence: high
created: 2026-10-19
updated: 2026-10-19
---

What: The Lesley Wallace character agent is Hermes profile lesley-wallace at %LOCALAPPDATA%\hermes\profiles\lesley-wallace, created fresh with --no-skills, not cloned from the operator and not from altron. Standing instructions are the handoff Prompt 1 in SOUL.md. Model is grok-4.7 / xai-oauth with no local auth.json; it uses the root xAI grant. No Telegram token.
Why: Cloning the operator would copy Alltron skills and memory. Copying auth.json forks the OAuth grant. This is a Windows UGC project, so it belongs on the default tree.
Use when: opening, repairing, or briefing the Lesley bot.
Evidence: hermes profile show Lesley Wallace (lesley-wallace), gateway running, hermes auth status xai-oauth logged in, 2026-10-19.
