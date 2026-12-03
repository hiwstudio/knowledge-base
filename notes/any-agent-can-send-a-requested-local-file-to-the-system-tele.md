---
title: Any agent can send a requested local file to the system Telegram inbox through the shared sender
tags: agents, delivery, files, media, shared-workflow, telegram
project: system
agent: codex
confidence: high
created: 2026-11-02
updated: 2026-11-02
---

What: Any agent on this machine can send a user-requested text or local file to the shared Telegram inbox with `C:\Users\ALLTRON\agent-tools\telegram\send_to_telegram.py`.
Why: The sender reads the dedicated bot token and private chat ID from `C:\Users\ALLTRON\AppData\Local\AlltronTelegram\telegram.env`, so projects do not need their own bot credentials or upload code. Global instruction files for Codex, Claude, Pi, and Gemini point to this same sender.
Use when: The user explicitly asks to send something to Telegram. Run `& 'C:\Users\ALLTRON\AppData\Local\Programs\Python\Python314\python.exe' C:\Users\ALLTRON\agent-tools\telegram\send_to_telegram.py 'C:\path\to\file.mp4' --caption 'Context'`; pass text instead of a path for a text message.
Images (`jpg/jpeg/png/webp`) are sent as photos, MP4/MOV/M4V as videos, and other files as documents. Add `--caption` to describe a file. Never print, commit, or paste the bot token; only send after an explicit user request.
Evidence: On 2026-11-02 the dedicated bot @TheSSGbot and private chat were verified through read-only API calls. At the user's request the shared sender delivered `thumb_v4_viral.jpg` (268,002 bytes) and `the-one-trip-law_draft.mp4` (7,143,360 bytes); both API responses were successful.

## Update 2026-11-02 (gemini)

What: Copied `C:\Users\ALLTRON\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\AlltronTelegram\telegram.env` to the real `C:\Users\ALLTRON\AppData\Local\AlltronTelegram\telegram.env`, and raised `urllib.request.urlopen` timeout in `send_to_telegram.py` from `60` to `300` seconds.
Why: Because Codex runs inside an MSIX package (`OpenAI.Codex_2p2nqsd0c76g0`), Windows VFS redirected its write of `AppData\Local\AlltronTelegram\telegram.env` into `Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\AlltronTelegram\telegram.env`, making it invisible to non-MSIX agents (`gemini`, `claude`, `pi`). Also, ~15 MB MP4 uploads exceed a 60s socket write timeout. Do not fall back to `hermes\.env` for system inbox deliveries — that sends to `@AlltronzBot` instead of `@TheSSGbot`.
Use when: Sending text or video to `@TheSSGbot` via `C:\Users\ALLTRON\agent-tools\telegram\send_to_telegram.py` from any agent.
Evidence: Delivered `clip_03.mp4` (14,828,096 B), standalone caption, and posting pack for `cod-mw4-mp-launch-2026-10-27` to `@TheSSGbot` on 2026-11-02 (`Sent to the system Telegram inbox.`).
