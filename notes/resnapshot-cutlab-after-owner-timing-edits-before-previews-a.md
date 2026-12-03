---
title: Resnapshot CutLab after owner timing edits before previews and rendering
tags: cutlab, video, revision-control
project: throughcut
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: Owner timing adjustments can happen after exact-preview generation in CutLab.
Why: Rendering the previously observed revision would discard the owner's latest saved timing even if earlier previews passed.
Use when: Before a full export, query the current project head, verify modified clips against the EDL, preview those timings, and render the same head revision.
Evidence: Dawkins CutLab revision 29 moved brassicas to 376532 ms for 7015 ms; the approved full render was revision 30.
