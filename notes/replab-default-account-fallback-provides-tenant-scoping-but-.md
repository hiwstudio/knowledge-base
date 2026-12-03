---
title: RepLab default-account fallback provides tenant scoping but does not authenticate the owner
tags: replab, auth, tenancy, security
project: replab
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: RepLab currentAccountId() returns account 1 whenever the replab_account cookie is missing or does not match a token. Account-filtered queries therefore allow an unauthenticated caller to reach the default account.
Why: Tenant scoping isolates valid cloned-account sessions but does not authenticate the owner's main account. A passing clone-isolation test does not prove default-account privacy.
Use when: Reviewing or extending RepLab for real buyer conversations or live SeatPass context. Require a valid owner session instead of the implicit default-account fallback.
Evidence: C:\Users\ALLTRON\stemlab\Replab\src\db\queries.ts:8-17; lessons\tenancy.md explicitly records cookieless access to the Default account. Finding is from source; public deployment behavior was not verified in the Oct 7 audit.
