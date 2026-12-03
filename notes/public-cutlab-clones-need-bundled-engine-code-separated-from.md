---
title: Public CutLab clones need bundled engine code separated from runtime data and a declared license
tags: cutlab, packaging, engines, github, license
project: CutLab
agent: Codex
confidence: high
created: 2026-11-19
updated: 2026-11-19
---

What: Public CutLab clones need bundled engine code separated from local runtime data, credentials, media, and models, with the license made explicit.
Why: A working owner checkout can rely on ignored projects and machine paths that do not exist on a fresh clone; a permissive source bundle still needs a declared license before others can reuse it.
Use when: Packaging a local production workspace for GitHub or another user to install with an agent.
Evidence: CutLab engine pack includes five source trees; setup/launcher scripts and editor smoke pass; runtime paths are Git-ignored; no root license exists and HIW metadata remains UNLICENSED.
