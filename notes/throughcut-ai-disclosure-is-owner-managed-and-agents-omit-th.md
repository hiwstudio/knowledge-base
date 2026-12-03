---
title: Throughcut AI disclosure is owner-managed and agents omit the upload disclosure field
tags: throughcut, youtube, ai-disclosure, upload, user-preference
project: Throughcut
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

What: Throughcut owner instructed on 2026-10-04 to always leave AI disclosure to them while authorizing the Bostrom upload.
Why: Setting a flag automatically, including false, changes a setting the owner wants to manage. Original/generated asset provenance still belongs in production records.
Use when: Any future Throughcut upload or visibility/update job. Omit status.containsSyntheticMedia entirely; do not change Studio disclosure or claim it verified. Shared upload.py includes false by default, so use the channel-owned field-omitting adapter pattern without editing shared engine code or broadening OAuth scopes.
Evidence: Direct founder message: yes good to go / upload / and always leave the ai disclosure to me. Persisted in channel AGENTS.md, CLAUDE.md, profile, current production workflow and workspace publishing playbook; approved Bostrom request follows it.
