---
title: CutLab render API output must be a safe basename, then copy its artifact into the channel
tags: cutlab, api, render, windows
project: CutLab
agent: codex
confidence: high
created: 2026-10-01
updated: 2026-10-01
---

What: CutLab render API `output` is a basename, not a filesystem path; it only accepts letters, digits, hyphens, and underscores.
Why: The API validates and appends the project render location/extension itself, so passing an absolute path is rejected.
Use when: Naming an export through `/api/v1/projects/{id}/render`; provide a unique safe stem, then copy the completed artifact into the channel workspace.
Evidence: Revision 55 render rejected an absolute Windows path with `E_VALIDATION: output name must be alphanumeric -_`; basename `bugatti_r55_elevenlabs_raw` rendered successfully.
