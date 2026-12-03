---
title: Mhidey category labels belong in shop metadata while product records store category IDs
tags: website, netlify, admin, categories
project: Mhidey Empire
agent: codex
confidence: high
created: 2026-10-01
updated: 2026-10-01
---

What: Keep category labels in shop metadata and each product's category ID in the product record.
Why: The storefront, filters and admin can share one category list, while a one-time Netlify Blob migration adds new categories without replacing owner-edited prices or deletions.
Use when: Adding a shop category or moving products between categories in Mhidey Empire.
Evidence: Node migration/admin tests passed; live /catalogue reports version 3 with four Corporate Wear products.
