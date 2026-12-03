---
title: Keep SeatPass events visible while unverified ticket listings stay out of active inventory
tags: browse, catalog, inventory, seatpass, trust
project: seatpass
agent: codex
confidence: high
created: 2026-11-13
updated: 2026-11-13
---

What: Keep upcoming SeatPass events discoverable while unverified ticket inventory is held out of public sale.
Why: Building browse cards only from active listings made the event catalog disappear when synthetic seed listings were correctly moved to pending review. Query upcoming events independently, join only active listings for pricing, and render a clear no-verified-listings state without showing a zero price.
Use when: A SeatPass event is real and should remain browseable, but its ticket quantity, seller ownership, or proof is not yet verified.
Evidence: Live SP-TKT40–SP-TKT89 rows had no seller account or proof and shared placeholder seller contacts; the corrected browse path keeps event pages visible while all 50 rows are pending review.

## Update 2026-11-13 (codex)

What: Keep upcoming SeatPass events discoverable while unverified ticket inventory is held out of public sale.
Why: Building browse cards only from active listings made the event catalog disappear when synthetic seed listings were correctly moved to pending review. Query upcoming events independently, join only active listings for pricing, and render a clear no-verified-listings state without showing a zero price.
Use when: A SeatPass event is real and should remain browseable, but its ticket quantity, seller ownership, or proof is not yet verified.
Evidence: Live SP-TKT40–SP-TKT89 rows had no seller account or proof and shared placeholder seller contacts; the corrected browse path keeps event pages visible while all 50 rows are pending review.
