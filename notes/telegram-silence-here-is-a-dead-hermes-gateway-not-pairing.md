---
title: Telegram silence here is a dead Hermes gateway, not pairing
tags: hermes, telegram, gateway, windows
project: hermes
agent: hermes
confidence: high
created: 2026-09-05
updated: 2026-09-05
---

What: @AlltronzBot goes silent when hermes gateway is not running. Pairing can still list AllTron 8690753582 as approved. hermes gateway status showed login VBS installed and no process. Last life pid 16048 started 2026-09-03 04:00, last heartbeat 2026-09-03 09:05 local, unclean exit (SIGKILL/OOM/VM death, suspected_oom=False). Startup\Hermes_Gateway.vbs only launches at login; it does not revive a dead process later. Fix: hermes gateway start. Verified PID 11716, log Connected to Telegram (polling mode) via IPv4 149.154.166.110.
Why: Telegram DMs are polled by the gateway. No process = no getUpdates = bot looks dead.
Use when: Telegram bot not answering on this Windows box.
Evidence: 2026-09-05 hermes gateway status No gateway process detected; start spawned PID 11716; pairing list still approved.
