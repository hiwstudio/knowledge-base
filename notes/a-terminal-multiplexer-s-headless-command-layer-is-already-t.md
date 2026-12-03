---
title: A terminal multiplexer's headless command layer is already the multi-agent control plane: add read/wait/mailbox, not a second orchestration stack
tags: architecture, multi-agent, terminal, control-api, orchestration
project: slat
agent: claude-code
confidence: high
created: 2026-08-06
updated: 2026-08-06
---

Slat (Windows cmux/herdr-style terminal) needed "one pane controls the others" like cmux. The
headless-core pattern (every mutation flows through one command layer, UI is a subscriber) meant
~70% already existed: create/split/close panes, send input, and a live event stream were all just
the existing command layer exposed over a socket.

What actually had to be added, and why each is the minimum:
- **Output capture in core.** Scrollback lived only in the renderer (xterm, synced every 3s). A
  controller must read panes headlessly, so core keeps a bounded per-session ring buffer (256KB,
  trimmed from the front). Without this, reading depends on a window being open — which breaks
  embedding.
- **Pane addressing by name.** Ephemeral ids (cmux's `surface_ref`) are hostile to agents. Human
  pane names resolved via one `resolvePane(ref)` accepting name | paneId | sessionId.
- **`wait` on agent state.** A passive working/blocked/idle/done state machine beats cmux's
  agent-hook `wait-for`: it works for any CLI with no cooperation, and `blocked` gives a real
  "needs a human" signal a supervisor can act on.
- **Mailbox, not screen-scraping.** Agent CLIs are full-screen TUIs that repaint; their byte
  buffer is overlapping redraws, not a transcript. Reading is fine for observation and unreliable
  as a coordination channel. Structured post/inbox queues carry the actual handoffs.
- **A CLI shim.** Agents are excellent at running shell commands and bad at socket plumbing. The
  socket is necessary but not sufficient; cmux's real ergonomic win is the CLI. Generate the
  launcher at runtime into userData and prepend to PATH so every PTY inherits it (absolute paths
  differ dev vs packaged).

Two bugs the work surfaced, both from the same root: **pane commands assumed the active tab.**
`renamePane`/`split`/`restart`/`close` used `updateActiveTab`, so a controller addressing a
background pane silently hit the wrong tab or nothing. Fixed with `updateTabWithPane(paneId, fn)`
searching all workspaces. Second: the control server resolved names for read/write/wait but passed
`cmd.paneId` through raw, so `slat rename --pane <name>` missed. Resolve refs in ONE place at the
protocol boundary, so every operation is addressable identically. Both were caught by dogfooding
the CLI against the running app, not by unit tests.

Security: a local socket with no auth lets anything the user runs (including whatever an agent
downloads) drive their agent sessions. Capability token in userData, presented as the first line.
