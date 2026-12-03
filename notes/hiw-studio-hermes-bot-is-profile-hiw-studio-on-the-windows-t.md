---
title: HIW Studio Hermes bot is profile hiw-studio on the Windows tree
tags: hermes, hiw, profile
project: hiw
agent: hermes
confidence: high
created: 2026-11-01
updated: 2026-11-01
---

What: The HIW Studio agent is Hermes profile hiw-studio at %LOCALAPPDATA%\hermes\profiles\hiw-studio. Fresh --no-skills profile, not cloned from the operator. Working directory is C:\Users\ALLTRON\HIWstudio. Model is grok-4.7 / xai-oauth with no local auth.json. No Telegram token.
Why: HIW work belongs in that bot, not in the operator chat. Cloning the operator would copy Alltron skills. Copying auth.json forks the OAuth grant.
Use when: opening or repairing the HIW Studio bot.
Evidence: hermes profile show HIW Studio (hiw-studio), gateway running, hermes auth status xai-oauth logged in, 2026-10-19.
