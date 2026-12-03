---
title: FlowDeck attaches local reference images by intercepting Flow's file chooser over CDP, with product-prefixed file names because Flow's picker identifies uploads only by name
tags: flowdeck, google-flow, reference-images, cdp, upload, design
project: flowdeck
agent: claude-code
confidence: medium
created: 2026-09-11
updated: 2026-09-11
---

﻿Built 2026-09-11 into FlowDeck v0.2.0 (C:\Users\ALLTRON\FlowDeck\flowdeck) plus products/flowdeck_job.py (Mhidey Empire).

DESIGN DECISIONS THAT MATTER
- Upload from disk goes through the worker's chrome.debugger session: Page.enable, then Page.setInterceptFileChooserDialog {enabled:true}, add a chrome.debugger.onEvent listener for Page.fileChooserOpened BEFORE the trusted click on "Upload media", then DOM.setFileInputFiles {files: absolute paths, backendNodeId}, then turn interception off in finally. Chrome may refuse setFileInputFiles unless the extension has "Allow access to file URLs"; the error message names that switch.
- Flow's asset picker identifies uploads ONLY by file name, and every Mhidey product folder uses the same names (01-product-front.png ...). The job builder therefore copies references to products/_flowdeck/refs/<PID>-<name>. Unique name means identical bytes, so "already in the picker, skip the upload" is safe, and a duplicate upload is harmless.
- Submitting clears the attached references, so the actuator attaches them before EVERY prompt. It first removes leftover ingredients (aria-label "Ingredient"), and after typing checks the ingredient count again, because TRUSTED_TYPE begins with Ctrl+A + Delete.
- Prompt files are collapsed to one line in the builder, so a typed newline can never act as Enter.
- Several outputs are saved as <filename>-01..-04.<real ext from blob.type>; collect moves them into results/ taking the next free number, never overwriting.
- A reference upload or attach failure is a HARD STOP (job paused), never a transient retry: generating without references burns credits on useless images.
- The rights dialog is answered by the job author's explicit flag (--agree-upload-rights -> project.agreeUploadRights). The default waits up to 30 min and notifies.
- Detector: awaitNewTiles(snap, timeout, count) returns the first `count` new ready tiles once their src+size signature holds for the stability window. Fewer than count waits out the deadline, then salvages what arrived.

Verified offline: node --check on all src, test_schema.js (references + outputsPerPrompt + reset-on-changed-references), flowdeck_job.py selftest, sample build for P002/P061. The live extension run is still pending.
