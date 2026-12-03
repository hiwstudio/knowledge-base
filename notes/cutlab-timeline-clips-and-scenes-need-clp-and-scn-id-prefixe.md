---
title: CutLab timeline clips and scenes need clp_ and scn_ ID prefixes
tags: cutlab, api, edl, throughcut
project: CutLab
agent: codex
confidence: high
created: 2026-09-30
updated: 2026-09-30
---

What: CutLab timeline clips use generated IDs matching clp_ followed by 2–12 lowercase letters or digits; scenes use the scn_ prefix.
Why: The apply endpoint validates explicit IDs before committing any operations, so invalid clip IDs reject the whole timeline transaction.
Use when: An importer submits add_clip or add_scene operations with explicit IDs.
Evidence: The Brian Greene import first returned HTTP 422 with pattern ^clp_[a-z0-9]{2,12}$; clp_ and scn_ IDs then committed successfully as revision 17.
