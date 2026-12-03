---
title: Wrangler Pages commands should auto-load the project-root wrangler.jsonc without --config
tags: cloudflare, pages, wrangler
project: throughcut-table
agent: codex
confidence: high
created: 2026-10-30
updated: 2026-10-30
---

What: In Wrangler 4.156, Pages commands reject an explicit --config wrangler.jsonc path even when the standard config is in the Pages project root; omit --config and let Wrangler discover wrangler.jsonc.
Why: Pages supports its standard project-root configuration but does not accept a custom config path for these commands.
Use when: A Pages dev or deploy command fails with “Pages does not support custom paths for the Wrangler configuration file.”
Evidence: Throughcut Table's first deploy failed with that error; removing --config from the package scripts allowed the production deployment to complete.
