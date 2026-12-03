---
title: A stale OpenRouter API key can 402 'insufficient credits' on paid endpoints even when the account balance and playground both check out fine
tags: openrouter, api-key, billing, debugging, video-generation
project: idea-lab
agent: claude-code
confidence: high
created: 2026-09-01
updated: 2026-09-01
---

Hit this calling POST https://openrouter.ai/api/v1/videos (minimax/hailuo-3): consistent
402 "Insufficient credits" (limit_source: openrouter_credits) across 4 retries on two
different stored keys (OPENROUTER_API_KEY and OPENROUTER_VIDEO_API_KEY from ~/.env).
GET /api/v1/credits on the same key showed a healthy balance (~$22 of $52 remaining, no
per-key limit). The user then generated the same model successfully in OpenRouter's own
web Playground on the same account - ruling out the account/model/balance as the cause.

Root cause: the stored API keys were stale/scoped wrong for this endpoint even though
they still worked for other calls (e.g. image gen via gemini_image.py's openrouter
backend). A freshly generated key from openrouter.ai/settings/keys fixed it immediately,
same request body, same script.

Method: when a 402/403 persists across retries with different keys but the account
balance looks fine, don't keep guessing at request-body causes - have the user try the
same model in OpenRouter's own Playground UI first. If that works, the key is the
variable to fix, not the request.
