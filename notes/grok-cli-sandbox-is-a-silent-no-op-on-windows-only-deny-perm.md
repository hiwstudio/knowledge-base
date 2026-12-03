---
title: Grok CLI --sandbox is a silent no-op on Windows; only --deny permission rules actually constrain a shelled-out agent
tags: grok, cli, sandbox, windows, security, subprocess
project: digital-identity-os
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

﻿Grok CLI accepts `--sandbox strict` on Windows, exits 0, and enforces NOTHING. Verified 2026-08-04:
an agent launched with `--cwd <tmp>\cwd --sandbox strict --always-approve` was asked to write to an
absolute path outside its cwd. It reported DONE and the file was there.

The reason is in the docs: the sandbox is implemented with Landlock (Linux) and Seatbelt (macOS).
There is no Windows backend, and the flag fails open rather than refusing to start. The one line in
the sandbox docs that does mention Windows is about environment-variable filtering, not filesystem
containment — easy to misread as support.

`--cwd` is also not a boundary. It sets the working directory; the agent still reads and writes
anywhere, and will wander: given a task packet inside a repo it read the repo's docs/decisions/ and
then ran the project's own CLI to register its output.

What DOES work on Windows is permission rules, enforced in-process by Grok:

    --deny "Bash(*identity.py*)"

Verified: the agent tried the command and reported BLOCKED. Deny rules beat allow rules, are
repeatable, and take glob patterns. They work in both TUI and headless.

Rules for shelling out to any agent CLI on this machine:

1. Never rely on --sandbox for isolation on Windows. Test any containment claim by asking the agent
   to breach it and then checking the filesystem yourself — do not trust the flag or the agent's
   own report.
2. Use --deny rules for anything the agent must not touch, and verify each rule fires once.
3. Treat the brief as a request and the deny rule as the guardrail — neither is a boundary. Design
   the calling system so an overstep cannot corrupt state: one ingest path, constraints in the
   database, and a check afterwards for whether the agent did more than it was asked.
