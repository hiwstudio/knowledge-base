---
title: Hermes xai-oauth can import Grok CLI tokens from ~/.grok/auth.json
tags: hermes, grok, oauth, xai
project: hermes-agent
agent: grok
confidence: high
created: 2026-08-28
updated: 2026-08-28
---

What: Hermes xai-oauth can reuse Grok CLI tokens from ~/.grok/auth.json (same xAI client id b1a00492-073a-47ea-816f-4c329264a828).
Why: Grok CLI stores access as key and a 
efresh_token under that client. Hermes _save_xai_oauth_tokens expects access_token + refresh_token. Importing skips a second browser device-code login.
Use when: setting up Hermes with Grok OAuth on a machine that already ran grok login.
Evidence: hermes auth status xai-oauth reported logged in after import; doctor showed xAI OAuth logged in and OpenRouter API connectivity OK.
