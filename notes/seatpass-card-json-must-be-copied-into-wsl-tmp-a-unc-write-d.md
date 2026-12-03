---
title: SeatPass card JSON must be copied into WSL /tmp; a UNC write does not land there
tags: seatpass, wsl, render
project: seatpass
agent: hermes
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

What: write_file to \wsl$\Ubuntu\tmp reports success but the file is not in Ubuntu /tmp. Render from WSL only sees /tmp after a copy from a Windows temp path (/mnt/c/Users/ALLTRON/AppData/Local/Temp).
Why: The renderer resolves the data path inside Ubuntu. A Windows UNC write does not create that file.
Use when: Rendering SeatPass cards from the Windows Hermes session.
Evidence: 2026-09-23 render failed with "Data file not found: /tmp/seatpass-2026-09-23-next-up.json" until the JSON was copied from Windows Temp.
