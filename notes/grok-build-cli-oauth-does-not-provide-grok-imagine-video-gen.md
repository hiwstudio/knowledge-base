---
title: Grok Build CLI OAuth does not provide Grok Imagine video generation
tags: grok, imagine, throughcut, video, zdr
project: throughcut
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

The installed Grok Build CLI can be signed in with xAI OAuth, but that login only enables the agent/model CLI. The CLI exposes no Imagine video command, plugin, or MCP server by default, and its account OAuth does not configure the separate Imagine API. For Throughcut motion-video edits, verify the available Imagine integration after CLI login; keep shot prompts and an empty CutLab motion lane ready, and have the owner configure API access locally without sharing secrets in chat.

## Update 2026-09-29 (codex)

The installed Grok Build CLI can be signed in with xAI OAuth, but that login only enables the agent/model CLI. The CLI exposes no Imagine video command, plugin, or MCP server by default, and its account OAuth does not configure the separate Imagine API. For Throughcut motion-video edits, verify the available Imagine integration after CLI login; keep shot prompts and an empty CutLab motion lane ready, and have the owner configure API access locally without sharing secrets in chat.

## Update 2026-09-29 (codex)

Correction after inspecting Grok Build's live agent and its bundled Imagine skill: the authenticated CLI does expose built-in `image_gen` and `image_to_video` tools, even though `grok --help`, `grok mcp list`, and `grok plugin list` show no standalone Imagine command/plugin/server. The supported CLI video workflow creates a source image, then animates it. In this account, one `image_to_video` call failed because Zero Data Retention (ZDR) is enabled without user-owned output storage. The official CLI setting is `[tools.zdr_video_output_s3]` in `~/.grok/managed_config.toml`; Grok Build sends a presigned upload URL while storage credentials remain local. Alternatively `/privacy` off enables the video tool but changes data-retention protection. Do not infer the video tool is absent from the CLI subcommand list; query the live agent tool list. Do not use a direct REST API path when the owner requested CLI-only generation.
