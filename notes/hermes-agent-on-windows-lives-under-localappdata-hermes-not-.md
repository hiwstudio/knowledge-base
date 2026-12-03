---
title: Hermes Agent on Windows lives under LOCALAPPDATA\hermes not ~/.hermes
tags: hermes, windows, install
project: hermes-agent
agent: grok
confidence: high
created: 2026-08-28
updated: 2026-08-28
---

What: Hermes Agent on native Windows installs to %LOCALAPPDATA%\hermes, not ~/.hermes.
Why: The official install.ps1 default HermesHome is LOCALAPPDATA\hermes. Config, .env, skills, and the git checkout all live there. Looking in C:\Users\<name>\.hermes will miss a working install.
Use when: installing or configuring Hermes Agent on Windows.
Evidence: 2026-08-28 install.ps1 -SkipSetup -NonInteractive succeeded; hermes v0.20.6; HERMES_HOME=C:\Users\ALLTRON\AppData\Local\hermes
