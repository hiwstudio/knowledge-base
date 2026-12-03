---
title: CutLab Sounds Add must place a clip and unlock normal timeline drag
tags: cutlab, audio, sounds, timeline, drag, ingest
project: CutLab
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-23
---

A sound-library import completing is not the same as adding a sound to the edit. CutLab's Add action must wait for durable ingest, refresh the head revision, and then commit an add_clip at the current playhead on a free role-matched audio track (creating one when needed). After import, the fixed catalog filename can map back to the ready project asset so the same library card enters the normal pointer-drag workflow and repeated Add actions avoid duplicate ingestion.
