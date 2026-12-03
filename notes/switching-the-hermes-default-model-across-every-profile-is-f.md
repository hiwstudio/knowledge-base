---
title: Switching the Hermes default model across every profile is four config keys per profile plus the provider API key
tags: alltron, grok, hermes, model, openrouter, profiles
project: AlltronOS
agent: Hermes
confidence: high
created: 2026-09-30
updated: 2026-10-02
---

Symptom: every session failed with 403 'personal-team-blocked:spending-limit' on grok-4.7 (xAI credits), including the ClipAble scoring brains, for two days.

Fix (per profile; default home is %LOCALAPPDATA%\hermes, others under profiles\<name>):
  HERMES_HOME=<home> hermes config set model.default deepseek/deepseek-v4.1-flash
  HERMES_HOME=<home> hermes config set model.provider openrouter
  HERMES_HOME=<home> hermes config set model.base_url https://openrouter.ai/api/v1
  HERMES_HOME=<home> hermes config set model.api_mode chat_completions
Setting model.provider CLEARS base_url and api_mode (they belonged to xai-oauth/codex_responses), so set them AFTER the provider, in that order.
Profiles isolate secrets: OPENROUTER_API_KEY from %LOCALAPPDATA%\hermes\.env must also be present in profiles/<name>/.env or those profiles fail with a missing-credentials error. accessclub, accessclub-social and altron were missing it.
Switching only the session model is NOT enough: with provider still xai the model name goes to api.x.ai and returns 401 'User not found'.
Verify with `hermes config get model` in each home and one live chat/completions call. All 6 homes (default, accessclub, accessclub-social, altron, seatpass, seatpass-social) now run deepseek/deepseek-v4.1-flash on openrouter until the Grok quota resets (Friday).

## Update 2026-10-02 (Hermes)

Current state (2026-10-02): all six homes are back on grok-4.7 / xai-oauth / https://api.x.ai/v1 / codex_responses. Live POST https://api.x.ai/v1/responses returned HTTP 200, status completed. The DeepSeek detour was only while the Grok weekly quota was blocked (403 personal-team-blocked:spending-limit).

Per profile (default home is %LOCALAPPDATA%\hermes, others under profiles\<name>), set in this order because setting model.provider CLEARS base_url and api_mode:
  HERMES_HOME=<home> hermes config set model.default <model>
  HERMES_HOME=<home> hermes config set model.provider <provider>
  HERMES_HOME=<home> hermes config set model.base_url <url>
  HERMES_HOME=<home> hermes config set model.api_mode <mode>
OpenRouter route: deepseek/deepseek-v4.1-flash, openrouter, https://openrouter.ai/api/v1, chat_completions. Grok route: grok-4.7, xai-oauth, https://api.x.ai/v1, codex_responses.
Profiles isolate secrets: OPENROUTER_API_KEY must also be in profiles/<name>/.env. Changing only the model name while provider is still xai sends the id to api.x.ai and 401s "User not found". Gateway re-resolves config each turn; no gateway restart required. Do not rewrite historical session rows.
