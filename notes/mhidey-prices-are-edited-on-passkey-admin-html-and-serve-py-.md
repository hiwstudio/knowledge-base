---
title: Mhidey prices are edited on passkey admin.html and serve.py writes products.js immediately
tags: mhidey-empire, admin, pricing, workflow
project: mhidey-empire
agent: hermes
confidence: high
created: 2026-09-14
updated: 2026-09-14
---

What: Owner admin is website/admin.html, not in the shop nav. serve.py checks a PBKDF2 passkey in admin.lock (project root, not website/), sets an HttpOnly cookie, then GET /admin/products and POST /admin/prices rewrite website/products.js. Shop updates without an operator apply step. /pricing.html 302s here.
Why: The inbox-then-tell-me-its-done flow was extra round trips and cache misses on Shop all.
Use when: Mhidey (or a later client site on this pattern) needs the owner to set or change prices herself.
How: Send /admin.html plus the passkey in chat only, never in the kb. serve.py must be the process on 8766.
