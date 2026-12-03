---
title: Next.js route origin checks should use the browser Host header instead of the internal request URL
tags: nextjs, auth, origin, windows
project: seatpass
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: Next.js can construct request.url with an internal hostname that differs from the browser origin. A literal origin===request.url.origin comparison rejected legitimate local SeatPass Reply Desk sign-in.
Why: Browser Origin and Host describe the actual accessed origin; the framework-internal URL can describe the bound server instead.
Use when: Validating same-origin mutations behind local Next.js host binding: require an HTTP(S) Origin and compare its host to the request Host header, not an arbitrary forwarded host.
Evidence: Local production sign-in initially returned Invalid request origin; switching the check to Host passed production owner login/sign-out and foreign-origin rejection tests. Source: workspaces/seatpass-reply-desk/src/lib/auth.ts.
