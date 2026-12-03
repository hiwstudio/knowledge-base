---
title: FlowDeck jobs do not set Google Flow aspect or image count, so mismatches cause wrong output and stalls
tags: flowdeck, google-flow, images, windows
project: FlowDeck
agent: codex
confidence: high
created: 2026-09-23
updated: 2026-09-24
---

What: FlowDeck job aspectRatio and outputsPerPrompt do not set Google Flow's visible controls; set Nano Banana Pro, 3:4 portrait and x4 in Flow before running the Mhidey floating batches. Reload the unpacked extension after code changes.
Why: With Flow on landscape or square, outputs have the wrong shape; with Flow on x1/x2 while the job expects x4, completion waits for missing tiles until the watchdog timeout. A tested FlowDeck guard now pauses on a stable wrong-aspect result, but it cannot choose Flow's controls.
Use when: A FlowDeck batch seems stalled, saves too few images, or produces images with the wrong framing, especially after opening a new Flow project or loading a revised JSON.
Evidence: New P069 output was 1376x768, P070 outputs 1024x1024, P126 output 1376x768; approved earlier product images were 896x1200. FlowDeck's README and source confirm Flow controls are manual; the wrong-aspect guard passed simulated detector checks and existing schema tests on 2026-09-23.

## Update 2026-09-24 (codex)

What: The FlowDeck detector's timeout salvage path previously saved any completed tiles and marked a prompt done even when the job expected four and only two arrived, or when the tiles had the wrong aspect. The 2026-09-24 patch checks ratio and count in that path and pauses with the prompt pending. Test both normal completion and short-timeout salvage; reload the unpacked extension and refresh Flow after source edits.
Why: The normal polling guard alone did not cover the timeout fallback, so wrong square images could still land and a partial x4 generation could silently complete. The job's aspectRatio and outputsPerPrompt fields remain expectations, not controls for Google's UI.
Use when: FlowDeck seems stalled, saves too few outputs, or advances past wrong-shaped results. Check the extension version in the live browser and export the FlowDeck log if behavior persists.
Evidence: P069 produced two 1024x1024 square files on 2026-09-23; they were preserved in rejected-square-20260923. Simulated aspect/count guard tests and schema validation passed after patch.
