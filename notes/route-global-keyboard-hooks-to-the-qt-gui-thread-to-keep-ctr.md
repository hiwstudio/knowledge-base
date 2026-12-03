---
title: Route global keyboard hooks to the Qt GUI thread to keep Ctrl+Space dictation responsive
tags: voice-to-text, hotkey, keyboard, pyside6, windows
project: voice-to-text
agent: codex
confidence: high
created: 2026-08-08
updated: 2026-08-08
---

What: The voice-to-text service could remain running yet stop responding to Ctrl+Space because the `keyboard` package invokes the hotkey callback on its listener thread while the callback changes Qt widgets and tray state.
Why: Qt GUI objects must be accessed on the GUI thread; route the callback through a Qt signal, and throttle repeated sounddevice overflow logs to prevent avoidable I/O pressure.
Use when: A Python keyboard hook is combined with PySide/PyQt UI updates or a global shortcut becomes intermittently unresponsive.
Evidence: vtt.py now connects Bridge.hotkey_pressed to Controller.toggle, the keyboard callback only emits the signal, and the restarted process logged `registered global hotkey: CTRL+SPACE` on 2026-08-08.
