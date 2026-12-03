---
title: A Tailscale Funnel that accepts TCP then drops TLS at the public ingress is fixed by funnel reset plus re-enable, and WebFetch on this PC is never an outside reachability test
tags: tailscale, funnel, networking, clipable, debugging, method, outage
project: clipable
agent: claude-code
confidence: high
created: 2026-09-11
updated: 2026-09-11
---

Measured 2026-09-11, ClipAble outage number three.

SYMPTOM: https://clipable.tail72cd86.ts.net unreachable for users. Node Running, Online, no health warnings, relay connected (London 150ms), funnel capability present (ports 443,8443,10000), cert domain present, MagicDNS on, funnel status "Funnel on", app on 127.0.0.1:8000 returning 200. Yet a TLS handshake to every public ingress IP (from dns.google A records) failed with SSLEOFError: TCP connects, TLS is dropped.

CLUE: the public ingress IPs had changed that day, from 176.58.x to 209.177.145.x. The node's Funnel registration looked fine locally but was stale at the ingress.

FIX: tailscale funnel reset, then tailscale funnel --bg 8000. Same network, same IPs, immediately after: TLS OK in ~2s and /login 200 on both ingress IPs. No approval prompt was needed because the funnel capability was already granted.

METHOD TRAPS, both of which produced wrong conclusions earlier in the same saga:
- WebFetch in this Claude Code environment egresses from THIS PC. The web log proved it: a WebFetch to the ts.net URL arrived from 100.106.244.126 (the tailnet, via MagicDNS) and a WebFetch to the Cloudflare URL arrived from this PC's public IP. So "it loads from outside your network" was never tested, and an earlier outage was wrongly blamed on the user's ISP.
- A real outside test must bypass MagicDNS: resolve the name through dns.google, then curl --resolve host:443:<public ingress ip>. That tests the path phone users take.
- isitdownrightnow.com reported "DOWN, unreachable for more than 20700 days" both before and after the fix. It has no real data for this host; do not cite it as evidence.
- Read the app's web.log before theorising: client IP says which route a request came through (127.0.0.1 or a forwarded public IP = Cloudflare, 100.x = tailnet) and whether real users are getting 200s.
