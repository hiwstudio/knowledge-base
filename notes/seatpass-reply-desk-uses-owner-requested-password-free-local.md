---
title: SeatPass Reply Desk uses owner-requested password-free local access and monochrome visuals
tags: seatpass, reply-desk, user-preference, local
project: seatpass
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

The owner explicitly requested removal of the Reply Desk password and Vercel-inspired monochrome visuals on October 7, 2026. The standalone app now opens directly at localhost:3210, binds to 127.0.0.1, retains same-host origin checks for writes, and preserves existing buyer data. Do not reintroduce a password without a new owner request. Browser validation must allow existing buyers: the owner can add real conversations between agent turns, so a production smoke must not assume an empty database. Public deployment would require a separate access design.
