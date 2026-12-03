---
title: CPU-limited WAR RANKED countdown rails can use per-rank transparent Remotion stills in CutLab
tags: waw, war-ranked, remotion, cutlab, alpha
project: waw
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: For CPU-limited WAR RANKED edits, render one transparent Remotion PNG per rank and place each state on its own CutLab overlay clip when a full-length animated alpha render is too slow.
Why: A 65-second 1080x1920 animated VP9-alpha render took many minutes to estimate, while five still states rendered quickly; CutLab preserved their PNG alpha and synchronized each state to the edit cuts.
Use when: The Countdown Rail only needs to advance at rank cuts and the user needs an editable CutLab assembly on this machine.
Evidence: WAR RANKED 001 CutLab revision 22; five-state Remotion stills composited correctly into a 65-second 1080x1920 preview.
