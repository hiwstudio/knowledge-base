---
title: WAR RANKED phone picks save through an isolated protected Funnel mount without changing ClipAble
tags: clip-planner, funnel, mobile, security, tailscale, war-ranked, waw, workflow
project: waw
agent: codex
confidence: high
created: 2026-10-03
updated: 2026-10-03
---

What: WAR RANKED phone planners use an additive /war-ranked mount on the existing ClipAble Tailscale Funnel host, proxying127.0.0.1:8770; retain root->8000 and /verafab->8780. Independent private-link login protects pages and writes; no Tailscale phone sign-in is required. Do not reset Funnel or turn off443 globally.
Why: A public Funnel alone would expose unauthenticated canonical pick writes, and absolute /api/picks would hit ClipAble. Mount-aware routes, Origin checks, secure signed cookies, revision conflict checks and history archives keep the workflow isolated.
Use when: A user wants phone selection without JSON downloads. Complete my picks writes the existing episode canonical picks and series planner-status.json; browser drafts are device-local until completion. New v3 pilot planners are discovered automatically. Legacy local save servers lack conflict checks; use the mobile URL on both devices when editing concurrently.
Evidence: C:/Users/ALLTRON/channel/channels/warriors-at-war/production/war-ranked/mobile-planner/README.md and deployment-verification.json; actual public ingress HTTPS200 on three addresses, private login and anonymous-write denial checked; isolated multi-clip/history/stale-save tests passed. Windows sign-in startup installed separately. MagicDNS100.x is not a public-path test: resolve via public DoH and connect ingress with valid TLS/SNI.
Windows gotcha: default exec identity is GREATNESS/CodexSandboxOffline, elevated exec is GREATNESS/ALLTRON. Private-folder ACL must allow the actual owner too; locking it to only the sandbox identity breaks owner startup. No keys belong in KB notes.

## Update 2026-10-03 (codex)

What: As of 2026-10-03, all eight registered channel spaces use one protected Clip Planner hub at /clip-planner, backed by one loopback service on8770; WAW and All Tron existing episodes are active adapters.
Why: Independent channel Funnel/startup edits coupled otherwise isolated apps. The public outage was TLS EOF at all three public ingress addresses despite healthy local8000/8770 backends and intact routes; same-mount refresh failed, coordinated snapshot-guarded Funnel re-registration restored all three addresses.
Use when: Adding ranking episodes or repairing shared phone planning. Read C:/Users/ALLTRON/channel/workspace/integrations/clip-planner/README.md; do not create per-channel services, mounts or Startup entries. Clips arrays are authoritative; preserve canonical channel-folder picks, use allowed-Origin/auth checks, history and revision conflicts.
Compatibility: Funnel may strip mount paths; numeric-only old WAW episode URLs redirect to channel-scoped shared URLs. Existing WAW private access is reused; no credential value belongs in notes. Only one shared Startup entry remains; the former entry is recoverably backed up.
Evidence: Shared integration test_server.py passed five isolated tests; verify_public.py measured HTTPS200 plus ClipAble401 on all three DoH-resolved public ingress IPs, private login, eight cards, WAW005/All Tron001/002, unauthorized-save denial and unchanged WAW004 picks hash. Browser confirmed saved Audi replacement02:35-02:48 and5/7 rows without phone overflow.
Limit: Do not attribute the stale-ingress trigger to a specific other agent without command evidence. Funnel reset is only an explicitly scoped shared-outage repair with all current routes snapshotted/restored, never a planner deployment step.

## Update 2026-10-03 (codex)

What: The owner wants only WAW (warriors-at-war) and All Tron (all-tron) visible in the shared Clip Planner home. Hide the other six, never remove their registry entries, channel files or saved picks.
Why: Focus the home screen on active ranking production while retaining an easy way to enable another channel later.
Use when: Update workspace/integrations/clip-planner/visible-channels.json; its ordered visible_channels list is read on each page load. No new link, server restart, Funnel mount or channel-registry change is needed to adjust that list. Navigation visibility is not access control; authenticated direct routes remain intact.
Evidence: Seven isolated tests passed, including hiding/re-enabling without registry edits and unchanged real pick hashes. Public HTTPS checks showed exactly two tiles, eight preserved registered channels, working WAW005/All Tron001/002 and anonymous-write denial. ClipAble PID and all Funnel mappings were unchanged during the one code-deployment restart.
