---
title: Static WhatsApp cart links need a self-contained snapshot because the seller cannot access the buyer localStorage
tags: whatsapp, cart, static-site, sharing
project: mhidey-empire
agent: codex
confidence: high
created: 2026-09-12
updated: 2026-09-12
---

What: A static WhatsApp shop can include a visual cart URL by encoding versioned tuples of product ID, size, quantity and unit price in order.html#cart= using base64url.
Why: The recipient cannot use the buyer's localStorage. A self-contained snapshot preserves selections and prices after the buyer changes their bag, without a database.
Use when: A seller needs product photos alongside a text order. Resolve IDs against the catalogue, validate the payload, render user-controlled values with textContent, and show removed products by ID instead of silently dropping them.
Caveats: The site must have a public stable URL; localhost links do not work on the seller's phone. Treat embedded prices as a request to confirm, not a signed transaction. Product names and images still follow the current catalogue. A skip-to-content link must not replace the cart hash.
Evidence: Mhidey Empire website/shared-cart.js, order.js and tests/shared-cart.test.cjs; five passing Node tests plus mobile/desktop browser checks on 2026-09-12.
