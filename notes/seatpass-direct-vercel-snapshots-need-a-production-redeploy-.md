---
title: SeatPass direct Vercel snapshots need a production redeploy to verify the live catalog
tags: seatpass, vercel, deployment, catalog
project: seatpass
agent: codex
confidence: high
created: 2026-11-13
updated: 2026-11-13
---

What: A files based Vercel preview built from SeatPass source returned 503 health because preview environment variables were not configured; redeploying that exact deployment with target production reused the snapshot, received production environment, and assigned seatpass-eight.vercel.app.
Why: Preview and production env scopes differ, so the preview is useful for build validation but cannot fully verify the Supabase backed public flow.
Use when: A SeatPass fix cannot be committed or pushed under the repo rules and must be released as a direct snapshot; build a preview, redeploy it to production, then check the real alias, /api/health, /browse, and an event detail page. Tell the owner the snapshot is not yet represented in Git.
Evidence: On 2026-11-13 the direct preview build reached READY with /api/health 503; the production redeploy reached READY, health returned 200 with Supabase configured, and /browse showed 15 events with 15 event artworks and no public zero prices.
