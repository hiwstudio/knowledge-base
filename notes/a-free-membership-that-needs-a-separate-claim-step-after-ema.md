---
title: A free membership that needs a separate claim step after email confirmation converts nobody, so make confirmation the membership
tags: throughcut, community, funnel, membership, conversion, website
project: throughcut
agent: claude-code
confidence: high
created: 2026-11-24
updated: 2026-11-24
---

The Throughcut Table (free weekly roundtable) had 5 signups, 4 confirmed emails and 0 members on 2026-11-24 (/api/state). Joining took: email -> confirm link -> come back -> open a sheet -> "claim seat". Every confirmed person stopped before the last step.

Fix: when membership costs nothing, POST /api/verify sets member_tier/member_status/member_since in the same UPDATE as the consent. Keep a one-click "Activate my seat" for anyone confirmed before the change.

Also learned in the same audit: a members' site loses trust when it shows locked placeholder content (fake "dossiers"), thumbnails of removed videos, process text (spam guidance, consent steps) in the hero, and no scheduled session. Show only live videos and real data; when there is no session, say "members hear the date first" instead of an empty card.
