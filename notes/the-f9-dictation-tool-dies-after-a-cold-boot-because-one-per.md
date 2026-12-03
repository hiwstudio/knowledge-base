---
title: The F9 dictation tool dies after a cold boot because one persistent InputStream wedges; open a fresh stream per recording
tags: audio, windows, python, dictation, troubleshooting
project: voice-to-text
agent: claude-code
confidence: high
created: 2026-07-27
updated: 2026-07-27
---

What: `C:\Users\ALLTRON\voice-to-text\` is a self-built speech-to-text tool (F9 -> record -> faster-whisper
-> paste at cursor; triggered with Fn+F9). `vtt.py` is the main script: tray icon, floating mic overlay,
`keyboard` global hook, `sounddevice`, `faster_whisper`, single-instance mutex — two pythonw copies is the
healthy steady state. `vtt.cmd` launches `.venv\Scripts\python.exe vtt.py --model small.en --hotkey f9`.
`vtt.log` appends; a "ready" line means hooked and listening.

Why: root cause found 2026-06-25. `vtt.py` used to open ONE `sd.InputStream` at startup and hold it open
24/7. On a cold boot the logon task launches vtt before the Windows audio stack is ready, so PortAudio
opens the stream against a not-yet-ready default device and wedges into permanent "input overflow" —
vtt.log floods with `[vtt] audio status: input overflow` even while idle. The F9 hook still toggles but
recording captures nothing, so it presents as "F9 does not work", and a process-alive watchdog can never
detect it.

Fix: `toggle()` now opens a FRESH `InputStream` per recording (open on record-start, `stop()` + `close()`
on record-stop), so every F9 uses the current fully-initialised default mic. A 25s Delay was added to the
logon Start trigger so the keyboard hook registers after the input stack settles.

Use when: F9 dictation stops responding. Diagnose with `Get-Content vtt.log -Tail 20` — a flood of "input
overflow" means the audio stream wedged (restart); no "recording..." line on F9 means a stale keyboard
hook, which also happens after sleep/resume (restart, or the Wake Restart task).

Evidence: watchdog set up 2026-06-23 — `vtt-watchdog.ps1` (modes ensure/restart) plus scheduled tasks
"VTT Dictation - Start" (logon), "VTT Dictation - Wake Restart" (Power-Troubleshooter event 1), "VTT
Dictation - Crash Check" (every 10 min). To test the hotkey programmatically use the venv:
python -c "import keyboard; keyboard.send('f9')" — SendKeys {F9} does NOT work, the keyboard lib matches
on scancode.
