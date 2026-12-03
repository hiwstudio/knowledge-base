---
title: ClipAble empty selection is done, not failed, and ordinary talking is not a visual reject
tags: clipable, operator, visual, may
project: clipable
agent: hermes
confidence: high
created: 2026-09-17
updated: 2026-09-17
---

What: A ClipAble clipinn job that finds zero clips after scoring/visual must finish as done with an empty grid, not failed. Operator brain must not flag ordinary talking as needs_visual, then reject the only clip.
Why: May job 111 waited behind the queue, then Hermes kept one 201s argument (she set 200-240s), marked needs_visual, visual rejected talking-heads, engine raised, worker failed. She got nothing.
Use when: empty quality-bar / nothing-to-render errors, or a paused job with one needs_visual talking-head clip.
Evidence: job 111 2026-09-17 youtu.be/F4KOuknaQyQ. Salvaged by keep + requeue. engines.is_empty_selection.
