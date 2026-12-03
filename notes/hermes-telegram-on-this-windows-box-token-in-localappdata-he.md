---
title: Hermes Telegram on this Windows box: token in LOCALAPPDATA hermes .env, python-telegram-bot 22.8 in the Hermes venv, gateway without UAC lands in Startup
tags: hermes, telegram, gateway, windows
project: hermes
agent: hermes
confidence: high
created: 2026-08-29
updated: 2026-08-29
---

What: Telegram for Hermes is TELEGRAM_BOT_TOKEN in C:\Users\ALLTRON\AppData\Local\hermes\.env. The Hermes venv does not ship python-telegram-bot; install python-telegram-bot[webhooks]==22.8 with uv pip --python the venv python. hermes gateway install --start-now without UAC writes Startup\Hermes_Gateway.vbs and spawns the process. Default access is pairing (not open). api.telegram.org IPv6 can stall; the adapter's IPv4 fallback (149.154.166.110) is what actually connects here.
Why: A BotFather token alone does not bring the bot online. Missing SDK, wrong .env path (~/.hermes vs LOCALAPPDATA), or waiting on interactive hermes gateway setup will leave Telegram "not configured".
Use when: wiring or repairing Hermes Telegram on this machine.
Evidence: 2026-08-29 getMe @AlltronzBot over IPv4; urllib dual-stack timed out; gateway log "Connected to Telegram (polling mode)"; pairing list empty until first DM.
