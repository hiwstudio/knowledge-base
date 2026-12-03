---
title: Cloudflare signup Telegram alerts should be deduplicated and contain no subscriber email
tags: cloudflare, d1, privacy, signup, telegram, throughcut
project: throughcut-table
agent: codex
confidence: high
created: 2026-10-31
updated: 2026-10-31
---

For Cloudflare Pages signup alerts, use an INSERT DO NOTHING and D1's affected-row count to notify only on genuinely new subscribers; conditionally notify again for an explicit resubscribe. Send the Telegram request through context.waitUntil and catch failures so the signup acknowledgement and confirmation email are unaffected. Store the bot token as a Cloudflare Secret and keep subscriber addresses out of the Telegram payload.

## Update 2026-10-31 (codex)

What: Verify the full production secret-name list after changing any Cloudflare Pages Secret, before redeploying.
Why: In this incident, after adding TELEGRAM_CHAT_ID, Wrangler no longer listed TELEGRAM_BOT_TOKEN; the cause was not established. Cloudflare encrypts and does not reveal Secret values, so a missing Secret must be restored by its owner.
Use when: Adding or rotating Pages production Secrets, especially when the feature depends on a pair of values.
Evidence: Wrangler's 2026-10-31 production listing showed only TELEGRAM_CHAT_ID after the update; after the owner restored the token, it showed both names. Deployment 35902b49 then succeeded.

## Update 2026-10-31 (codex)

What: Verify the complete production secret-name list after changing a Cloudflare Pages Secret, then validate the alert with a fresh signup.
Why: After adding TELEGRAM_CHAT_ID, Wrangler no longer listed TELEGRAM_BOT_TOKEN; the cause was not established. Cloudflare encrypts Secret values, so a missing Secret must be restored by its owner. Duplicate or verified addresses intentionally do not send repeat alerts.
Use when: Adding or rotating Pages Secrets and confirming Telegram signup alerts.
Evidence: Wrangler showed both Telegram Secret names after restoration; deployment 35902b49 succeeded and the owner confirmed a fresh signup delivered its alert on 2026-10-31.
