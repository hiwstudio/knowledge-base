---
title: Static shop checkout without payments: localStorage bag plus a wa.me prefilled-order link rebuilt on every render
tags: web, ecommerce, whatsapp, checkout, static-site, pattern
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-10
updated: 2026-09-10
---

﻿What: a static shop with no payment provider can still have a real cart: bag in localStorage, checkout = an <a target=_blank> whose href is rebuilt on every bag render as https://wa.me/<digits>?text=<encodeURIComponent(order)>. Order text lists name, product code, colour, size, qty, line price and total.
Why: Mhidey Empire (2026-09-10) sells through TikTok/WhatsApp. The owner wanted shoppers to use a bag and checkout, then settle payment in chat.
Use when: any client site that sells but has no payments yet (SeatPass-style human-confirmed sales too).
How: use an anchor, not window.open (popup blockers kill window.open from async code). WhatsApp only prefills; the customer still presses send, so say so in the UI copy. Validate stored bag lines against the catalogue (id, colour, size, integer qty) before rendering them into innerHTML. The native <dialog>.showModal() drawer gives focus trapping and Esc handling for free; set display:flex only on dialog[open], or the closed dialog shows.
