---
title: Verify SeatPass social prices against active Supabase listings at design time
tags: seatpass, supabase, social, inventory
project: seatpass
agent: codex
confidence: high
created: 2026-10-17
updated: 2026-10-17
---

What: Verify price-bearing SeatPass social drafts from active upcoming Supabase listings at design time.
Why: Sample data, old approved posts, and crawled Browse pages can be stale; using them can promote expired events or outdated prices.
Use when: On Windows, the WSL workspace may fail with Wsl/E_ACCESSDENIED and the default sandbox may block Supabase fetches. If the local read-only query is required, request approved network elevation, use credentials only inside the local process, and never print or send secret values elsewhere.
Evidence: On 2026-10-17, WSL startup and the sandboxed Supabase fetch failed; an elevated read-only query succeeded, then the NFL, SoFi Stadium, and Metallica official pages verified the selected event facts.
