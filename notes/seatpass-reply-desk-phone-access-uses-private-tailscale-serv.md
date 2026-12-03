---
title: SeatPass Reply Desk phone access uses private Tailscale Serve on port 8443
tags: funnel, network, reply-desk, seatpass, tailscale
project: seatpass
agent: codex
confidence: high
created: 2026-10-08
updated: 2026-10-10
---

Reply Desk phone access is configured using Windows Tailscale Serve --bg --https=8443 http://127.0.0.1:3210. URL https://clipable.tail72cd86.ts.net:8443/ is tailnet-only; the phone must connect to the same Tailscale network. Existing Funnel routes on 443 remain unchanged. Both local and private HTTPS dashboard returned 200. Keep computer awake and app running. Never reset shared Funnel routing to modify this app. The app remains password-free; network membership controls access.

## Update 2026-10-08 (codex)

Supersedes the initial private Serve setup: owner explicitly approved public Funnel activation on October 8, 2026 after requesting browser-only access matching Clip Planner. HTTPS clipable.tail72cd86.ts.net:8443 now Funnels to an independent loopback3212 private-link gateway, which proxies password-free local Reply Desk3210. Phone requires neither a Tailscale app nor typed password. Private generated link is in ignored data/phone-link.txt; never store its key in notes. Gateway uses fragment bootstrap, 30-day Secure/HttpOnly signed cookies, same-origin mutations, anonymous API/export denial, login throttling. start-phone.ps1 launches both services hidden. Existing443 routes unchanged. Public DoH ingress with valid TLS/SNI confirmed anonymous401, login204, dashboard/API200, validation400 and foreign-origin403. PC must remain awake with both services running. No public Funnel reset is needed.

## Update 2026-10-10 (codex)

Reply Desk startup on Windows: workspaces/seatpass-reply-desk/start-phone.ps1 checks local ports 3210 and 3212 and starts missing production server + phone gateway hidden. When invoked across the WSL UNC share, default PowerShell policy blocks the unsigned script; run it with Windows PowerShell -NoProfile -ExecutionPolicy Bypass -File on this specific project script. This is process-scoped; the script itself was inspected. On Oct 10 2026 both services started. Verified WSL local root on 3210 returned 200, unauthenticated gateway root/API on 3212 returned expected 401, Windows tailscale.exe serve status retained Funnel 8443 -> 127.0.0.1:3212, and external https://clipable.tail72cd86.ts.net:8443/ returned expected 401. The 401 indicates the public gateway is responding and requires the private fragment link in ignored data/phone-link.txt. Never print or disclose its key.
