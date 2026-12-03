---
title: Freeze scans for authored graphic plates must distinguish planned holds from stalled footage
tags: video, ffmpeg, qc, throughcut
project: Throughcut
agent: codex
confidence: high
created: 2026-10-12
updated: 2026-10-12
---

What: Match every freezedetect event against declared static-graphic intervals before judging an interview edit. Preserve the raw detector log and emit a separate interpretation with the matched shot ID; fail or inspect unmatched events.
Why: A deliberately held explanatory plate has identical decoded frames, so it legitimately triggers a freeze detector. Globally ignoring freezes would also hide real stalled interview footage.
Use when: Combining moving source footage with designed still diagrams/title references. Confirm entry and exit frames and limit tolerances to frame rounding, not seconds.
Evidence: Throughcut jre-1428-greene-universe-lifetime/qa/black-freeze-interpretation.json matched fourteen exact planned holds, found zero unmatched freezes and no black events; complete decode verified16737frames. Source and reference boundary samples inspected.
