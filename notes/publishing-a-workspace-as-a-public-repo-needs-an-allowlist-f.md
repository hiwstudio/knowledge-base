---
title: Publishing a workspace as a public repo needs an allowlist for data-heavy folders, a no-reply commit email and a fresh-clone rescan
tags: github, packaging, public-release, secrets
project: alltron-systems
agent: claude-code
confidence: high
created: 2026-12-03
updated: 2026-12-03
---

What: 2026-12-03 eleven systems were published as public repos under hiwstudio, plus alltron-systems (README + install.ps1 that clones each into its expected folder under $HOME).
How: git init in place (so updates are just commit+push), shared denylist .gitignore (env, tokens, cookies, dbs, media, logs, .bak), then a regex secret scan of the index, then gh repo create --public --push, then a shallow fresh clone of every repo rescanned.
Gotchas: channel/ holds live YouTube OAuth tokens, client_secret.json, TikTok account registries and account Gmail addresses in workspace/registry/channels.md, so it uses an ALLOWLIST .gitignore (system docs, templates, integration code; no channels/<real>, no registry/channels.*). company-art/projects are client work: excluded. idea-lab runs hold downloaded TikTok media with paths over 260 chars: needs core.longpaths and media ignores. Commit author email is exposed on public repos: set user.email to the GitHub no-reply id+login address per repo (CutLab and ClipAble history already carry the personal email). A 42 MB push can drop mid-upload: retry. A naive sk- key regex matches words like "task-state-..."; anchor it with \b.
