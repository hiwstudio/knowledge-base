---
title: A PowerShell list holding one replacement pair flattens, so a bulk Replace loop swaps single characters and corrupts the file
tags: powershell, bulk-edit, data-loss, gotcha
project: systemlab-web-design-course
agent: claude-code
confidence: high
created: 2026-11-25
updated: 2026-11-25
---

﻿What: In Windows PowerShell 5.1, a one-element array of pairs like @(@('old','new')) is flattened to @('old','new'). So foreach($pair in $list) then walks the two strings, and $pair[0] / $pair[1] become single characters. A bulk Replace loop silently swapped every "1" for "3" across a whole report.
Why: The @() array operator unrolls a single nested array. Lists with two or more pairs nest correctly, so the bug only appears when a file happens to have exactly one replacement.
Use when: writing any PowerShell loop over a list of replacement pairs or tuples. Build each list with the unary comma (,@('old','new')), or use a hashtable or [pscustomobject] per replacement. Before writing, assert that each pair[0] is longer than one character. Keep the file in git (or copy it) before any bulk rewrite.
Evidence: systemlab-web-design-course Gate 1 run 3 (GATE-LOG.md). research/04-final-report.md was corrupted in both copies and rebuilt from the session text.
