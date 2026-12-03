---
title: Grok ZDR video storage uses local S3-compatible credentials
tags: grok, zdr, s3, r2, video
project: throughcut
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: Grok Build's ZDR video output uses a local `~/.grok/managed_config.toml` S3-compatible storage block, not an xAI API key.
Why: Grok presigns uploads to the user's bucket; only presigned URLs go to xAI, while storage credentials remain on the PC. Required fields are bucket, endpoint, region, and read_write key pair; read_only is optional for retrieval.
Use when: enabling Grok CLI image_to_video while keeping team ZDR enabled.
Evidence: xAI ZDR Video Storage docs (updated 2026-09-14); Cloudflare R2 supports S3 keys scoped to one bucket, endpoint `https://<ACCOUNT_ID>.r2.cloudflarestorage.com`, region `auto`.
Security: keep the bucket private; grant only object read/write on that bucket; never paste keys in chat. R2 includes a monthly free tier but requires adding R2 to the account and bills usage beyond the included tier.
