---
title: SeatPass Facebook comments are read in Business Suite Inbox under asset 1161918360338752, not the page profile id
tags: seatpass, facebook, comments
project: seatpass
agent: Hermes
confidence: high
created: 2026-09-25
updated: 2026-09-25
---

What: Page comments live in Meta Business Suite Inbox, Facebook comments tab, asset 1161918360338752. The tab badge mixes Page Comments and Group Comments. No Graph token is connected; the working read path is HermesSharedChrome over CDP.
Why: The page profile id returns the wrong Business Suite asset, and a "1 new" badge can be an old group comment while Page rows show only our own first comments.
Use when: the owner says check our comments, before any public reply.
Evidence: 2026-09-25 read of inbox/facebook. Group comment Tracey Huppe / CMA Fest / June 2. No reply sent. Workflow: stem/seatpass/workspace/social/comments.md
