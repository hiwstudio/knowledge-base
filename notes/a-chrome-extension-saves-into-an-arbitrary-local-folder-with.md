---
title: A Chrome extension saves into an arbitrary local folder with a File System Access handle picked once on a click and kept in IndexedDB, because chrome.downloads can only write under Downloads
tags: flowdeck, chrome-extension, file-system-access, downloads, gotcha
project: flowdeck
agent: claude-code
confidence: medium
created: 2026-09-11
updated: 2026-09-11
---

﻿Asked 2026-09-11: FlowDeck results went to Downloads, and the operator wanted them in products/<id>/results like a hand save.

WHY DOWNLOADS: chrome.downloads can only write relative to the browser's Downloads folder. No setting or path trick changes that per file.

FIX (FlowDeck v0.3.0): the File System Access API from the content script.
- On Resume (a user gesture), window.showDirectoryPicker({id, mode:'readwrite'}) picks the job's project.saveRoot folder once. The script checks handle.name === saveRoot, so picking the wrong folder fails loudly.
- The FileSystemDirectoryHandle is stored in IndexedDB (a new 'kv' store, db version bumped to 2). chrome.storage cannot hold handles.
- Later Resumes: requestPermission({mode:'readwrite'}) inside the click; the loop only calls queryPermission, and resume() refuses to start without a grant, so no credits are spent on images that can't be saved.
- Each image: walk saveDir (only the LAST segment is created, so a product-folder typo errors instead of making a stray folder), list names, pick the next free <saveName>-NN (any extension occupies a number), createWritable -> write(blob) -> close.
- The blob stays in the content context (captureImage already fetched it for the file type), and never crosses the message bus.

CAVEAT: a content script acts for the page origin, so the folder grant belongs to flow.google.com. A separate extension page would isolate it.

The Downloads path stays as the fallback (collect script) for prompts without saveDir.
