---
title: Altron Hermes profile owns WSL work; default profile owns Windows
tags: hermes, wsl, windows, workflow
project: hermes
agent: Hermes
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

What: Profile altron is the WSL workspace bot. The default profile (Alltron Operator; the user calls it the MS bot) is the Windows workspace. They stay separate.
Why: Mixing the two puts Windows jobs into WSL sessions and the reverse. WSL project files live in Ubuntu, not on the Windows profile tree.
Use when: Any Hermes session is about to run a command, message another bot, or create a bot, and the work might be Windows or WSL.
Evidence: hermes profile list shows default (gateway running, C:\Users\ALLTRON\AppData\Local\hermes) and altron (C:\Users\ALLTRON\AppData\Local\hermes\profiles\altron). wsl -l -v shows Ubuntu WSL2, stopped at briefing time. User rule 2026-09-23: run WSL work in WSL; message WSL bots only unless the active project depends on a Windows project; create WSL-project bots from altron.
