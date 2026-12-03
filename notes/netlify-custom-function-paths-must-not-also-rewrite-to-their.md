---
title: Netlify custom function paths must not also rewrite to their disabled default endpoint
tags: website, netlify, functions, routing
project: Verafab
agent: codex
confidence: high
created: 2026-10-03
updated: 2026-10-03
---

What: A Netlify v2 function with config.path is available only at its custom paths; its default /.netlify/functions/name endpoint is disabled.
Why: A forced TOML rewrite from the same custom path to that disabled default endpoint takes precedence and produces Netlify's HTML 404, before the handler runs.
Use when: Choosing routing for an owner admin/API on a Netlify static site. Use custom function paths alone, or remove config.path and use explicit TOML rewrites, rather than combining both on the same route.
Evidence: Verafab's deployed API returned the static 404 while its page function worked. Removing API config.path and retaining TOML rewrites passed hosted login, draft persistence, uploads and all three forms.
Reference: https://docs.netlify.com/build/functions/configuration/#routing
