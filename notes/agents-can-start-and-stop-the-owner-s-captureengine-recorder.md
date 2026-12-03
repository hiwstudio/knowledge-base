---
title: Agents can start and stop the owner's CaptureEngine recorder safely only through a log-checking controller, because its hotkey is a toggle
tags: capture, screen-recording, capengine, agent-tools, hotkey
project: systemlab-web-design-course
agent: claude-code
confidence: high
created: 2026-11-30
updated: 2026-11-30
---

﻿What: CaptureEngine (C:\Users\ALLTRON\capengine), the owner's tray screen recorder, has no IPC, only a global toggle hotkey (Ctrl+Alt+R). An agent can drive it by sending synthesized keystrokes (user32 keybd_event); the Python keyboard library's hook does accept them. Use C:\Users\ALLTRON\agent-tools\capture\capture.ps1 start|stop|status. It reads capture.log for the real state and only toggles when needed.
Why: The hotkey is a toggle, and the "saved" line can appear in the log well after the stop. A blind second press on 2026-11-30 started a new recording instead of confirming the stop.
Use when: Any task that needs a screen recording (course build sessions, demos). Only record when the owner has asked for a recording session, since it captures the whole screen. Log the saved file path in that project's build record.
Evidence: capture.log 2026-11-30 13:18-13:20: two test recordings, then a controller self-test where idle-stop was a no-op, double-start said "already recording", and stop returned the path.
