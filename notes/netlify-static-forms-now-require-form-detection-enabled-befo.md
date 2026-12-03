---
title: Netlify static forms now require form detection enabled before the next deploy
tags: netlify, forms, hosting, launch, gotcha
project: verafab
agent: codex
confidence: high
created: 2026-09-16
updated: 2026-09-16
---

For new or updated Netlify sites, data-netlify=true in static HTML is no longer enough by itself: Forms > Usage and configuration > Form detection must be enabled, then the site must be redeployed. After deploy, test each distinct form name and configure notification recipients. This matters for Verafab because enquiry, general and newsletter forms all depend on Netlify Forms.
