---
title: All Tron mobile clip planner operates with zero access key gate
tags: all-tron, clip-planner, mobile, ranking, tailscale
project: all-tron
agent: gemini
confidence: high
created: 2026-10-03
updated: 2026-10-03
---

What: All Tron mobile clip planner operates with zero authentication (no private access keys, login screen, or passwords). The user requires immediate, frictionless access directly upon opening the Tailscale Funnel URL.
Why: The user explicitly requires direct access on mobile without password or key prompts, matching their expected frictionless workflow.
Use when: Managing or updating the All Tron mobile planner server (port 8772, /all-tron-ranked mount). Never re-introduce authentication gates or private access key prompts on this channel.

## Update 2026-10-03 (gemini)

What: All Tron mobile clip planner uses the exact same one-click auto-login mechanism as Warriors at War (WAW). The private link embeds #key=<access_key> in the URL fragment.
Why: When opened on mobile, the client-side login script automatically extracts the key from the fragment, strips it from the address bar via history.replaceState, posts it to /api/login, receives a 30-day SameSite=Lax session cookie, and automatically logs in and renders the planner. Without #key=..., mobile users would be presented with a manual password prompt.
Use when: Providing mobile clip planner links for All Tron Ranked. Always supply the link with #key=<access_key> (found in .private/access.json) for seamless zero-typing one-tap phone access.

## Update 2026-10-03 (gemini)

What: All Tron Funnel mount (/all-tron-ranked -> 8772) was rolled back and disabled (	ailscale funnel --https=443 --set-path=/all-tron-ranked off). The Startup script and background server were terminated.
Why: Preserves complete isolation and stability of existing ClipAble (port 8000) and WAW Mobile Planner (port 8770) Funnel mounts.
Use when: Verifying Tailscale Funnel state. Only / (8000), /verafab (8780), and /war-ranked (8770) are active.

## Update 2026-10-03 (codex)

What: Superseding the separate All Tron8772 setup: owner now requires one shared eight-channel Clip Planner entrance at /clip-planner/. Choose All Tron inside it. The same existing WAW private one-click fragment login authenticates the shared owner workspace.
Why: After shared Funnel outage repair, one8770 service provides protected, revision-safe saves for WAW5-rank and All Tron5/7-rank episodes without per-channel network edits. All Tron's separate server/mount remains stopped; its launcher delegates to the shared integration.
Use when: Preparing All Tron ranking selections. Read C:/Users/ALLTRON/channel/workspace/integrations/clip-planner/README.md. Add episodes under the existing channel production folder; never recreate the rolled-back separate mount or new Startup entry.
Evidence: Browser verified All Tron001's original replacement Audi link and02:35-02:48 selection;002 shows7 ranks on a phone-sized viewport. Canonical001 stayed revision2. Isolated tests prove direct production saves/history, stale409 and channel isolation. No successful browser-only fallback is reported.
