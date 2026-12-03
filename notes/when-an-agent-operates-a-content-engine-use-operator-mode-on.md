---
title: When an agent operates a content engine use Operator Mode only; blur is default clip style
tags: engines, operator-mode, clipinn, clipping, defaults, workflow
project: channel-workspace
agent: grok
confidence: high
created: 2026-08-08
updated: 2026-08-08
---

# Engine operation rules (agent vs solo) + default clip style

## Rule 1 ? Operator Mode when an agent runs the engine
Whenever an AI agent (Claude Code, Grok, etc.) is operating a content engine (clipinn, viral-clip-engine, recap, etc.):

- **Always use Operator Mode** (AGENT_OPERATOR=1 / CLAUDECODE-detected operator path).
- The **agent is the intelligence layer** (scores moments, writes moments.json / visual_verdicts, answers selection handshakes).
- The engine's **built-in LLM (OpenRouter / Gemini / etc.) must NOT run** for selection/scoring.
- Engine built-in LLM is only for **independent solo runs** by the human with no agent operating the tool.
- Do not switch modes unless the user explicitly asks.

Agent operating engine ? Operator Mode ? agent acts as LLM  
Engine running independently ? engine's own LLM  

## Rule 2 ? Blur is default clipping style
When clipping / Shorts / clipinn / viral-clip-engine / any clip workflow:

- Default visual style = **blur**
- Do not auto-pick face, center, or split
- Only use another style if the user requests it

## Rule 3 ? Engine prompts go to the user
If the engine has interactive questions (style, font, captions, etc.), **ask the user** and use their answers ? do not assume defaults beyond Rule 2 (blur).

## Origin
User instruction 2026-08-08 (Channel Workspace / Warriors at War session). Apply to all future engine operations.
