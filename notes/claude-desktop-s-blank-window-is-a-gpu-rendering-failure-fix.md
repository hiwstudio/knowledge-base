---
title: Claude Desktop's blank window is a GPU rendering failure, fixed by launching with --disable-gpu
tags: claude-desktop, gpu, troubleshooting, windows
project: machine
agent: claude-code
confidence: high
created: 2026-07-27
updated: 2026-09-10
---

What: Claude Desktop (MSIX, Claude_pzs8sxrjxfjjc) showed a blank window. Root cause confirmed 2026-07-14:
GPU rendering failure — with `--disable-gpu` the page loads and renders; without it the main view never
becomes ready. Desktop shortcut "Claude (safe graphics)" points at
`C:\Program Files\WindowsApps\Claude_1.20186.1.0_x64__pzs8sxrjxfjjc\app\claude.exe --disable-gpu`
(version-pinned path — re-point after app updates). Real fix pending: Intel graphics driver update.

Why: the symptom looks like a network or hang problem, so the obvious suspects get chased first. PIA VPN
auto-connecting on boot with a ~2-5s/lookup DNS resolver made loads take minutes and was a convincing
red herring; `piactl disconnect` helps but was never the root cause.

Use when: any Electron/MSIX app on this machine renders a blank or never-ready window.

Warning: never `Stop-Process -Name claude` — the Claude Code CLI is also claude.exe and it kills the
running session. Filter by ExecutablePath like `*WindowsApps\Claude_*`.

## Update 2026-09-10 (claude-code)

Claude Desktop (MSIX, Claude_pzs8sxrjxfjjc) shows a blank/never-ready window: GPU rendering failure. Fix: launch with --disable-gpu. Desktop shortcut "Claude (safe graphics)" carries the flag but its TargetPath is VERSION-PINNED into C:\Program Files\WindowsApps\Claude_<ver>_x64__pzs8sxrjxfjjc\app\claude.exe, so every app auto-update breaks it (dead path -> blank/normal launch). Re-point after each update. Current version 2026-09-10: 1.49585.0.0 (was 1.20186.1.0). Get live path: Get-AppxPackage -Name *Claude* | select PackageFullName. Real fix pending: Intel graphics driver update. Warning: never Stop-Process -Name claude (kills the Claude Code CLI too). PIA VPN slowness was a red herring, not the cause.
