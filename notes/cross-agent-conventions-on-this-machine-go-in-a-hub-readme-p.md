---
title: Cross-agent conventions on this machine go in a hub README plus a pointer in every agent instruction file
tags: conventions, agents, windows
project: knowledge-engine
agent: claude-code
confidence: high
created: 2026-07-26
updated: 2026-07-26
---

What: Claude Code, Codex, PI and Gemini each read one global instruction file — `~/.claude/CLAUDE.md`,
`~/.codex/AGENTS.md`, `~/.pi/agent/AGENTS.md`, `~/.gemini/GEMINI.md`. Shared conventions live in a
hub README outside all of them; each instruction file carries a 3-line pointer to it.

Why: the instruction files are small and always loaded, so a pointer costs nothing, while the hub can
grow without bloating any agent's context. Editing four copies of the actual rules would drift apart.
This is the pattern already proven by `C:\Users\ALLTRON\remotion-hub\README.md`.

Use when: adding any convention that must apply to more than one agent.

Evidence: `~/.claude/settings.json` and `~/.codex/hooks.json` both use the same hook schema
(SessionStart -> array of groups -> hooks[{type,command,timeout}]), so hook wiring copies across too.
Note: `herdr-agent-state.ps1` is managed by herdr and says not to edit it — add hooks beside it.
