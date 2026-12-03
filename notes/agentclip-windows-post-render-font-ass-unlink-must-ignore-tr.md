---
title: AgentClip Windows post-render font/ASS unlink must ignore transient WinError 32
tags: agentclip, windows, ffmpeg, fonts, contentreward
project: contentreward
agent: gemini
confidence: high
created: 2026-11-02
updated: 2026-11-02
---

When running `agentclip.runner` on Windows (`GREATNESS`), `ffmpeg` child processes or Windows Defender may briefly hold a file handle on the temporary per-render `.ttf` font files (registered via `AddFontResourceExW(..., FR_PRIVATE, 0)` and copied into `run_dir/_fonts`) or the temporary `.ass` overlay file for a few milliseconds after `ffmpeg.exe` exits.

An unguarded `Path.unlink()` in `fonts.remove_from` or `render._cleanup` raises `PermissionError: [WinError 32] The process cannot access the file because it is being used by another process`, which aborts the `render_moment` loop AFTER the MP4 has already finished encoding.

Fix applied in `C:\Users\ALLTRON\content\contentreward\engine\agentclip\fonts.py` and `render.py`:
- Wrap post-render `unlink()` calls in a `try / except OSError:` block (after calling `RemoveFontResourceExW`) so transient Windows file-handle teardown never aborts a completed render.
