---
title: Grok Build /privacy opt-out does not bypass team ZDR video storage
tags: grok, zdr, video, throughcut
project: throughcut
agent: codex
confidence: high
created: 2026-09-29
updated: 2026-09-29
---

What: Grok Build's `/privacy` chooser set to Opt out does not bypass a separate team-level ZDR requirement for video output.
Why: The chooser governs coding-data retention/training preference; ZDR video tools additionally require a user-hosted S3-compatible output bucket or a team-admin policy change.
Use when: `image_to_video` is exposed in the authenticated CLI but returns a ZDR/storage error.
Evidence: On 2026-09-29, `/privacy` showed Opt out before and after selection; a built-in CLI `image_to_video` call still returned the ZDR storage block. No video output was produced.
Workflow: Respect a user request to use the CLI by invoking only Grok Build's built-in tool; don't make direct API calls. Don't keep retrying after the ZDR error. Preserve the existing Opt out state unless the user asks to change it.
