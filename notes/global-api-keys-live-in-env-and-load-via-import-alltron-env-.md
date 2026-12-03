---
title: Global API keys live in ~/.env and load via import alltron_env; project .env holds model/voice config and wins
tags: env, openrouter, python, secrets, setup
project: alltron
agent: claude-code
confidence: high
created: 2026-08-10
updated: 2026-08-20
---

C:\Users\ALLTRON\.env holds provider API keys ONLY (OPENROUTER_*, ELEVENLABS_API_KEY,
FISH_API_KEY, DEEPGRAM_API_KEY, TELEGRAM_CHAT_ID). Per-project .env holds model, voice,
ports, DB URLs — anything that differs per project.

Usage in any project:
    import alltron_env          # loads ~/.env then project .env (project overrides)
    key = alltron_env.require("ELEVENLABS_API_KEY")   # raises at startup if missing

Works anywhere because user PYTHONPATH is set to C:\Users\ALLTRON and the module lives there.

Deliberately NOT built: no /alltron-core package, no provider/service wrapper layer.
That's an interface with one implementation; add a wrapper the day a provider is
actually swapped.

Gotchas found while consolidating: 5 distinct OPENROUTER_API_KEY values existed across
projects (gpas, Allass, callapp, wickclip, shortvidcreate) — they are commented in ~/.env
until one is chosen. TELEGRAM_BOT_TOKEN is per-bot, not a shared secret, so it stays in
each project's .env.

## Update 2026-08-20 (claude-code)

C:\Users\ALLTRON\.env holds provider API keys ONLY (OPENROUTER_API_KEY,
OPENROUTER_VIDEO_API_KEY, ELEVENLABS_API_KEY, FISH_API_KEY, DEEPGRAM_API_KEY,
TELEGRAM_CHAT_ID). Per-project .env holds model, voice, ports, DB URLs — anything that
differs per project.

Usage in any project:
    import alltron_env          # loads ~/.env then project .env (project overrides)
    key = alltron_env.require("ELEVENLABS_API_KEY")   # raises at startup if missing

Works anywhere because user PYTHONPATH is set to C:\Users\ALLTRON and the module lives there.

Deliberately NOT built: no /alltron-core package, no provider/service wrapper layer.
That's an interface with one implementation; add a wrapper the day a provider is
actually swapped.

OPENROUTER resolution (2026-08-20): five different keys existed across projects. Three
were dead (401 "User not found"), one had $0 credits, one was overspent ($10 in, $12.28
used) — and OPENROUTER_VIDEO_API_KEY is on that same exhausted account. A fresh funded key
(~$30 remaining) is now the single global OPENROUTER_API_KEY, verified with a live
deepseek/deepseek-chat call.

Audit any key before trusting it — validity and BALANCE are separate questions:
    curl -H "Authorization: Bearer $KEY" https://openrouter.ai/api/v1/key      # valid?
    curl -H "Authorization: Bearer $KEY" https://openrouter.ai/api/v1/credits  # funded?
total_usage > total_credits means it is spent even though /key returns 200.

TELEGRAM_BOT_TOKEN is per-bot, not a shared secret, so it stays in each project's .env.
