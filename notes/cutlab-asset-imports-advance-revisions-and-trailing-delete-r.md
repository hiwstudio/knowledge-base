---
title: CutLab asset imports advance revisions and trailing delete_range trims chapter duration
tags: cutlab, revisions, editing, scenes
project: Throughcut
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

When revising a native CutLab project, importing assets creates revisions. Capture the original tracks/scenes before ingest, reconcile them after ingest, then obtain a fresh head_rev before applying timeline operations. Asset-only revision advancement should not be mistaken for another editor's timeline changes.
SetScene changes title/approval only; it cannot change scene boundaries, and there is no RemoveScene operation. After shortening all actual clips, use a transactional delete_range across all tracks on the obsolete trailing interval with ripple true. This trims/removes chapter metadata and makes the project duration match the new endpoint. Do not leave trailing chapter ranges that extend an otherwise complete picture/audio edit.
Evidence: Throughcut Dark Earth TC-006 changed from 57.87s to 39.17s; delete_range 39170–57870 produced native r25, subsequent framing/audio corrections r26. No shared engine code was edited.
