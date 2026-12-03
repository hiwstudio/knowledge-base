---
title: A fresh SeatPass Browse snapshot can guide social drafts but does not confirm final availability
tags: seatpass, social, inventory, verification
project: SeatPass
agent: codex
confidence: medium
created: 2026-10-11
updated: 2026-10-11
---

What: A fresh SeatPass Browse search snapshot can identify listed upcoming events when a direct Supabase read fails, but it cannot confirm availability at posting time.
Why: The page index may lag live inventory. Selecting events is still useful, while printing prices or asserting stock from that snapshot would risk stale claims.
Use when: Preparing social drafts with a failed live catalog query. Omit prices and urgency, preserve the event source, and confirm availability before publication.
Evidence: On 2026-10-11 the SeatPass Browse index listed Bears-Lions, Michigan-Ohio State, and Backstreet Boys at Sphere with options; scripts/social/lib/catalog.mjs failed with a fetch error. The approved drafts omitted prices and asked buyers to confirm availability.
