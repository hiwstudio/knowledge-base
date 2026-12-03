---
title: Updated Hermes requires ClipAble to use the supported tool session source
tags: clipable, hermes, compatibility, scoring
project: ClipAble
agent: codex
confidence: high
created: 2026-10-15
updated: 2026-10-15
---

What: Updated Hermes session creation rejects arbitrary --source labels such as clipable with invalid_params; ClipAble integrations must use the supported tool source.
Why: gateway/session_policy.py validates source against SURFACES (cli, tui, gui, acp, tool, oneshot). The generic startup message misleadingly calls this a model-connection failure.
Use when: Hermes is healthy but ClipAble scoring cannot initialize after an update. Use --source tool, scope --in to the job folder, select file tools (file,vision for visual review), and let worker rescue requeue when moments.json or visual_verdicts.json appears.
Evidence: Four ClipAble scoring jobs were accepted by Hermes and made successful grok-4.7 model/file-tool calls after the source change on 2026-10-15. The 36-check ClipAble suite passed. Scoring no longer needs --yolo or terminal tools.
