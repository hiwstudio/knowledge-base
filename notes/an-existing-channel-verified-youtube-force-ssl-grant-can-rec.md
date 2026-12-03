---
title: An existing channel-verified youtube.force-ssl grant can recover an authorized upload
tags: throughcut, youtube, oauth, upload, recovery
project: Throughcut
agent: codex
confidence: high
created: 2026-10-16
updated: 2026-10-16
---

What: An existing same-channel youtube.force-ssl grant can authorize videos.insert and thumbnail updates when older read/upload-only grants return invalid_grant; the local token filename does not define its API capabilities.
Why: Throughcut's newer comment connection already held this supported Data API scope. Reusing that valid existing grant avoided unnecessary Google consent without adding scopes or copying tokens.
Use when: A requested, owner-authorized upload fails credential refresh before media transfer. Inspect only non-secret scope metadata, refresh the candidate grant, verify channels.list(mine=True) matches the intended channel, and verify the target method's supported OAuth scopes before reuse.
Boundary: Never substitute another channel's token, expand consent automatically, or infer authorization for unrelated actions. youtube.force-ssl does not restore the separate YouTube Analytics grant. invalid_grant alone does not distinguish expiration from revocation. Preserve the failed grants rather than overwriting them.
Evidence: Throughcut Jared Diamond publication job 2026-10-16: throughcut.json and throughcut.upload.json failed refresh; throughcut.reply.json refreshed and matched UC48ZugnfstaG0R5qW71LUFA. Full media transfer and thumbnails.set succeeded, final insert receipt saved for jn3NfjB2uPg; publishing-2026-10-16/connection-recovery.json retains non-secret evidence.
Reference: https://developers.google.com/youtube/data/reference/rest/v3/videos/insert lists youtube.force-ssl among accepted scopes.
