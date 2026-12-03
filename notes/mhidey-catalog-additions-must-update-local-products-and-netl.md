---
title: Mhidey catalog additions must update local products and Netlify seed without overwriting admin blob edits
tags: catalog, images, mhidey, netlify, website
project: mhidey-empire-2026
agent: codex
confidence: high
created: 2026-09-27
updated: 2026-09-28
---

Mhidey website has two catalogue sources: website/products.js serves local preview via serve.py, while Netlify functions fall back to netlify/functions/seed.json and may prefer an admin-edited shop blob. For the 2026-09-23 collection, stage approved PNGs as web JPEGs, add 168 reviewed products to both local products.js and seed.json, then migrate new IDs into any existing blob once with catalogVersion 2 so admin-edited prices survive and later product deletions do not reappear. Unknown prices remain null (#0000) and unknown clothing sizes use To confirm for WhatsApp. P142 remains absent. On 2026-09-27 the site served 236 products through reserved local port 8766 and its own Cloudflare tunnel; Netlify was not deployed.

## Update 2026-09-28 (codex)

Mhidey website has two catalogue sources: website/products.js serves local preview via serve.py, while Netlify functions fall back to netlify/functions/seed.json and may prefer an admin-edited shop blob. For the 2026-09-23 collection, stage approved PNGs as web JPEGs, add 168 reviewed products to both local products.js and seed.json, then migrate new IDs into any existing blob once with catalogVersion 2 so admin-edited prices survive and later product deletions do not reappear. Unknown prices remain null (#0000) and unknown clothing sizes use To confirm for WhatsApp. P142 remains absent. On 2026-09-28 the production deploy to mhideyempire.netlify.app succeeded; the live /catalogue response returned 236 products and the P126 image returned HTTP 200. The project-specific Cloudflare tunnel is still a temporary local preview.
