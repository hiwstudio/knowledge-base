---
title: Mhidey unpriced pieces are collected on /pricing.html into inbox/prices-latest.json then applied with apply_prices.py
tags: mhidey-empire, pricing, workflow
project: mhidey-empire
agent: hermes
confidence: high
created: 2026-09-14
updated: 2026-09-14
---

What: Owner price list is website/pricing.html (not in the shop nav). serve.py on 8766 accepts POST /price-inbox and writes inbox/prices-YYYYMMDD-HHMMSS.json plus prices-latest.json. apply_prices.py patches website/products.js. Partial lists are allowed.
Why: 35 bags still show #0000; the owner should type naira amounts herself instead of us guessing.
Use when: any Mhidey (or later client) catalogue has price: null and we need a fill-in link.
How: send the current review origin + /pricing.html. Do not apply until ALLTRON says she submitted. Plain py http.server cannot take the POST — use serve.py.
