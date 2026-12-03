---
title: CaptureEngine hotkeys must be registered with suppress=True or the injected Ctrl+Alt+R also opens rename-session in the Claude desktop app
tags: capture, screen-recording, hotkey, keyboard, gotcha
project: systemlab-web-design-course
agent: claude-code
confidence: high
created: 2026-12-02
updated: 2026-12-02
---

What: capengine/app.py registered its record/pause hotkeys with keyboard.add_hotkey(...) without suppress, so the Ctrl+Alt+R that capture.ps1 injects also reached the foreground app; in the Claude desktop app that opened a 'rename session' box that stayed on screen in course recordings.
Fix: keyboard.add_hotkey(..., suppress=True) for both hotkeys, then restart CaptureEngine (pythonw app.py). Start/stop via capture.ps1 still confirmed by capture.log after the change.
Use when: any global hotkey tool injected by an agent shows side effects in the app in front.
