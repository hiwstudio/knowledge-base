---
title: Compare many generated candidates cheaply by building one labelled contact sheet per product, and keep the picks in a ledger file
tags: image-review, workflow, mhidey-empire, pillow, method, website
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-12
updated: 2026-09-12
---

﻿Mhidey Empire, 2026-09-12: picking one approved image per product from Flow batches, then wiring 68 products into the website.

CHEAP BULK VISUAL QA (the reusable trick)
Comparing 4 candidates x 51 products one image at a time would burn the context window. Instead, build ONE contact sheet per product with PIL: the product's own reference photo(s) first, then every candidate, each resized to a common height (420px) with its file name drawn above it, saved as a single JPEG. One image read per product, and the labels make the pick unambiguous ("floating-03.jpg"). 51 sheets cost about as much as 10 raw comparisons.
Persist the decisions to a plain picks.txt ledger (id, file, one-line reason) as you go, so a long session can be resumed and the operator can audit why each image was chosen.
Products with exactly ONE result need no looking at: the operator already confirmed them by leaving one file. Auto-approve those.

WHAT THE SHEETS CAUGHT
Results folders can contain images of the WRONG product from an earlier mixed run (P016 had 4 leopard/burgundy .webp files, P036 had a blue Coach tote). A file count alone would have approved one of them. Also P064 finished only 3 of 4 images, visible as a short sheet.

WEBSITE WIRING
website/products.js is a plain data file (window.SHOP.products); site.js renders cards, PDP and the WhatsApp order text from it. Approved images are staged as website/images/products/<PID>-floating.jpg (re-saved at quality 85: 68 files, 7 MB).
Operator decisions: drop the 12 invented placeholder products; any product without a price shows the literal "#0000". Implemented as price: null plus priceText()/lineText() helpers, priceOf() coercing null to 0 so the bag total stays a number, and the WhatsApp message asking for the price of #0000 lines.
Verify by serving the folder (py -m http.server 8765 --directory <website>) and loading it in a real browser tab: file:// pages are refused by the in-app preview, and a tab already pinned to a local file cannot navigate (open a new tab first).
