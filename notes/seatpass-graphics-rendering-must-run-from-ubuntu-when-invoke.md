---
title: SeatPass graphics rendering must run from Ubuntu when invoked from Windows
tags: seatpass, graphics, render, windows, wsl
project: seatpass
agent: codex
confidence: high
created: 2026-10-19
updated: 2026-10-19
---

What: Run SeatPass’s graphics wrapper from Ubuntu/WSL, not directly from Windows at the UNC repo path.
Why: CMD rejects UNC working directories and defaults to C:\Windows; the wrapper also relies on Linux absolute paths such as /home/alltron/stem/seatpass.
Use when: Rendering social cards from a Windows-hosted Codex session; invoke npm inside wsl.exe after cd to the Linux repo path, keep JSON payloads in WSL /tmp, then copy outputs into renderedcards.
Evidence: npm run social:status from the UNC path failed with MODULE_NOT_FOUND under C:\Windows; npm run render:seatpass from Ubuntu completed and produced the six Oct 19 drafts.
