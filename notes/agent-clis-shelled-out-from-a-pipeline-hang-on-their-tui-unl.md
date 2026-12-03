---
title: Agent CLIs shelled out from a pipeline hang on their TUI unless an output format is forced
tags: cli, grok, subprocess, pipelines, troubleshooting
project: digital-identity-os
agent: claude-code
confidence: high
created: 2026-08-03
updated: 2026-08-03
---

﻿Agent CLIs (grok, claude, and similar) default to an interactive TUI. Shelled out from a pipeline
with stdin closed, they do not fail — they sit at the TUI waiting for input until something kills
them. The symptom reads as "the model is slow" or "generation hung", which sends you debugging the
wrong layer entirely.

For the Grok CLI specifically, headless single-turn needs BOTH:

    grok --cwd <dir> --always-approve --output-format plain --prompt-file <file>

`--prompt-file` / `-p` alone is NOT enough. Without `--output-format`
(plain|json|streaming-json|streaming-messages-json) it still opens the TUI and hangs. Verify any
new agent-CLI backend with a trivial prompt and a short timeout before wiring it into a pipeline:

    grok -p "Reply with the single word: OK" --output-format plain

Expect real latency even so — that one-word round trip took 111s on this machine, so pipeline
timeouts want minutes, not seconds.

Two implementation rules that follow:

1. Write the subprocess log on the TIMEOUT path too. `subprocess.TimeoutExpired` carries partial
   `.stdout`/`.stderr` when `capture_output=True`. Raising before logging throws away the output of
   the exact run you most need to diagnose.
2. A failed auto-generation request must stay retryable, not be consumed. Auth failures, timeouts
   and rate limits are routine; a design where failure orphans the request row and forces a
   re-create is wrong from the first real invocation.

Confirmed working: Grok CLI given a written brief will generate images and write files to a target
folder unattended (4 master candidates, 864x1152 JPEG). It reads a task packet and respects scope.

Reference implementation: C:\Users\ALLTRON\UGC\backends.py (run_command, run_request) and the
grok-cli entry in C:\Users\ALLTRON\UGC\backends.json.
