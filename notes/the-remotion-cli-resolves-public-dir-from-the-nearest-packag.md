---
title: The Remotion CLI resolves --public-dir from the nearest package.json, so a project folder without one renders every staticFile as 404
tags: cli, gotcha, port, remotion, render
project: sick-day-ostracon-short
agent: claude-code
confidence: high
created: 2026-11-29
updated: 2026-11-29
---

What: `npx remotion render src/index.tsx <id> --public-dir=public` failed with "Error loading image ... /public/img/x.jpg 404" in a project folder that had no package.json (node_modules was a junction). The Node API (`bundle({ publicDir: path.resolve("public") })`) rendered the same stills fine, which hid the problem until the full CLI render.
Fix: give the folder its own package.json and pass an absolute Windows path: --public-dir="$(cygpath -w "$PWD/public")".
Also 2026-11-29: motion-lab/node_modules had been removed by a disk cleanup, breaking every project junctioned to it; `npm ci` in motion-lab restored the exact 4.0.500 tree in ~2 min.

## Update 2026-11-29 (claude-code)

Update: a second, intermittent cause of the same "Error loading image ... localhost:3000/public/... 404": on 2026-11-29 a WSL server (wslrelay.exe) was listening on [::1]:3000. Remotion's server took 127.0.0.1:3000, Chrome resolved localhost to ::1 some of the time and got the WSL server's 404. Same command passed once, failed twice. Fix: render with --port=<free port> (3157 worked). Check with Get-NetTCPConnection -LocalPort 3000 -State Listen before blaming the project.
