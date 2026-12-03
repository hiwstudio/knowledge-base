---
title: Granittas WhatsApp checkout must preserve the full cart while leaving unverified prices for store confirmation
tags: granittas, website, cart, whatsapp
project: company-art
agent: codex
confidence: high
created: 2026-10-15
updated: 2026-10-15
---

What: Granittas ordering uses a persistent browser cart and WhatsApp checkout to +2348082624342, with all item quantities, fulfilment preference and notes included.
Why: Current sizes, flavours and prices were not verified; monetary totals would invent catalogue facts. The message explicitly asks the store to confirm these and delivery fees before payment.
Use when: Extending Granittas ordering. Preserve the full cart in the WhatsApp message and explain that the customer taps Send; a wa.me URL cannot auto-submit an order.
Evidence: projects/granittas-2026-10-15-2/tests/cart.test.cjs passed eight tests; local and public-origin browser checks verified complete decoded checkout messages and saved selections.
