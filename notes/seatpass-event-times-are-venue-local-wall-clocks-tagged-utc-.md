---
title: SeatPass event times are venue-local wall clocks tagged UTC for display
tags: seatpass, catalog, timezones, events
project: seatpass
agent: codex
confidence: high
created: 2026-11-13
updated: 2026-11-13
---

What: SeatPass event_date values are venue-local wall-clock times tagged +00:00 for display.
Why: The date formatter forces UTC to preserve the stored hour; converting those values to the real venue offset would shift what visitors see.
Use when: Adding or correcting a kickoff/concert time. Verify the venue-local time from an official source, then store that same hour/minute with +00:00.
Evidence: lib/format.ts sets EVENT_TIME_ZONE to UTC and documents the display contract; the six corrected NFL kickoffs were verified against team schedules.
