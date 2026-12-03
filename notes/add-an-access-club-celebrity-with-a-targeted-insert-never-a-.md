---
title: Add an Access Club celebrity with a targeted insert, never a production reseed
tags: accessclub, celebrity, roster
project: accessclub
agent: Codex
confidence: high
created: 2026-10-06
updated: 2026-10-06
---

What: Add one Access Club celebrity with a targeted insert. Never run pnpm db:seed against production to add a name.
Why: db:seed deletes every celebrity user and rebuilds the roster. A new name needs a user, a CelebrityProfile, and the four standard tiers only.
Use when: The owner asks to add a celebrity to the live site.
Evidence: workspace/tools/add-jennifer-aniston.ts dry-run then apply via prod.sh. Photo goes in public/celebrities, credit in src/data/celebrity-media.ts, and must be deployed before the profile points at /celebrities/<slug>.jpg. Jennifer Aniston is live at /celebrity/jennifer-aniston. No fake reviews.
