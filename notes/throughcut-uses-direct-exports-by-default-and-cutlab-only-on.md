---
title: Throughcut uses direct exports by default and CutLab only on owner request
tags: throughcut, workflow, cutlab, ffmpeg, mixfix, user-preference
project: Throughcut
agent: codex
confidence: high
created: 2026-10-10
updated: 2026-10-10
---

What: Throughcut long-form and Shorts now default to a watchable direct-export draft. Do not import, assemble, preview or render in CutLab unless the owner requests it.
Why: The owner wants to review the MP4 first; mandatory editor provisioning adds ingest, timeline and preview overhead. Recent CutLab jobs genuinely used its EDL/API and local FFmpeg renderer, rather than merely opening a final MP4.
Use when: Starting or revising Throughcut content. Use operator-directed FFmpeg/channel helpers or suitable MixFix operations; preserve sources, edit/timing plans, caption/crop settings, separate stems and reproducible commands for a later editable import.
Guardrails: On request, build the full editable CutLab project, not a single flattened MP4. Preserve existing projects and approved bytes; no migration or extra render solely for approval. Keep QC, style, shelf promotion and separate upload authorization unchanged. Do not promise measured AI-credit savings; local FFmpeg rendering itself is not a paid generation call.
Evidence: Owner direction 2026-10-10 after approving Tyson discipline Short; channels/throughcut/AGENTS.md, docs/production-workflow.md and engine.md updated the same session. This is Throughcut-specific and does not change All Tron's editor requirements.
