---
title: ClipAble Hermes bot is profile clipable on the Windows tree
tags: hermes, clipable, profile
project: clipable
agent: hermes
confidence: high
created: 2026-11-11
updated: 2026-11-11
---

What: The ClipAble agent is Hermes profile clipable at %LOCALAPPDATA%\hermes\profiles\clipable. Fresh --no-skills profile, not cloned from the operator. Working directory is C:\Users\ALLTRON\ClipAble. Model is grok-4.7 / xai-oauth with no local auth.json. No Telegram token. The running worker was not restarted.
Why: ClipAble work belongs in that bot, not in the operator chat. Cloning the operator would copy Alltron skills. Copying auth.json forks the OAuth grant. Scoring still goes through brain.py on the existing worker.
Use when: opening or repairing the ClipAble bot.
Evidence: hermes profile show ClipAble (clipable), gateway running, hermes auth status xai-oauth logged in, no profile auth.json, 2026-10-19.
