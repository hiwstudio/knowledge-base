---
title: Public email signup endpoints should return generic acknowledgements instead of full send receipts
tags: throughcut, email, consent, security, cloudflare, gmail
project: throughcut-table
agent: codex
confidence: high
created: 2026-10-29
updated: 2026-10-29
---

Public signup endpoints that dispatch email should return only a generic acknowledgement. Full provider receipts may contain signed confirmation or unsubscribe URLs, message bodies, action URLs, and thread identifiers; keep them in the operator-only outbox. Require a deliberate user POST after opening a confirmation link, and use a confirmation POST for unsubscribe links, so automated email scanners do not silently grant access or remove consent. A provider-accepted receipt is not proof of delivery or inbox placement.
