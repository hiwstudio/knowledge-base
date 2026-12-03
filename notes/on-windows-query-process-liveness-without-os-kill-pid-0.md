---
title: On Windows query process liveness without os.kill(pid, 0)
tags: windows, python, process, hermes, clipable
project: ClipAble
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: On Windows use a read-only process handle (OpenProcess QUERY_LIMITED_INFORMATION and GetExitCodeProcess) to test whether a scoring process is alive.
Why: Python documents that Windows os.kill signals other than the console-control events use TerminateProcess, so the POSIX os.kill(pid, 0) liveness pattern is unsafe here.
Use when: Checking Hermes PID files, worker child processes or any Windows process before deciding to launch another copy. Treat access denied as alive to avoid duplicates.
Evidence: ClipAble brain.py now queries the handle; test_brain_process_probe_does_not_terminate_the_process verifies a live helper survives the probe and is reported stopped after exit. Python docs: https://docs.python.org/3.14/library/os.html#os.kill
