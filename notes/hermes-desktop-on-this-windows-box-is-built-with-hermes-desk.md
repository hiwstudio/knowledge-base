---
title: Hermes Desktop on this Windows box is built with hermes desktop, not silent Hermes-Setup.exe
tags: hermes, desktop, windows, install
project: hermes
agent: hermes
confidence: high
created: 2026-09-13
updated: 2026-09-13
---

What: After a CLI-only Hermes install, the Windows desktop app is produced by `hermes desktop` (npm ci + `npm run pack` in apps/desktop). The packaged binary is `%LOCALAPPDATA%\hermes\hermes-agent\apps\desktop\release\win-unpacked\Hermes.exe`. Launch with `hermes desktop --skip-build` (or `hermes desktop` after a stamp match). `desktop.disable_gpu` must stay true; the wrapper sets HERMES_DESKTOP_DISABLE_GPU=1 so Electron does not blank like Claude Desktop on this GPU.
Why: Official Hermes-Setup.exe is a Tauri GUI bootstrap, not NSIS. `/S` does not silent-install and the installer log can stall at mode=Install with no stages. GitHub releases have no .exe asset. Building from source with Hermes-managed Node v22.23.2 / npm 10.9.8 works; a cold npm ci can sit on cache-miss tarball fetches for 20+ min per package.
Use when: installing or launching Hermes Desktop on this machine, or tempted to silent-run Hermes-Setup.exe.
Evidence: 2026-09-13 hermes desktop --build-only exit 0; visible window title Hermes pid 31536; Start Menu shortcut Programs\Hermes.lnk -> hermes.exe desktop --skip-build.
