---
title: Google Flow moved to flow.google.com; its Upload media button clicks a hidden multi-file input that CDP can fill, followed by a rights consent dialog
tags: capture, cdp, flowdeck, google-flow, reference-images, upload
project: flowdeck
agent: claude-code
confidence: high
created: 2026-09-11
updated: 2026-09-11
---

﻿Live probe of Google Flow in Chrome, 2026-09-11, to see if FlowDeck can attach reference images.

- labs.google/fx/tools/flow now REDIRECTS to https://flow.google.com/ (projects at /project/<uuid>). FlowDeck's manifest and service-worker FLOW_URL still match only https://labs.google/*, so the panel will not mount until both are updated.
- The prompt box has: "Add ingredients to the prompt box" (+), "Agent", "Settings trigger" (shows model, e.g. Nano Banana 2, aspect and x4), and "Start generation" (arrow_forward). The aria-labels are stable hooks.
- "+" opens an asset picker (project scope dropdown, All/Images/Videos/Voices/Characters/Avatars/Uploads, search, Recent) with an "Upload media" button.
- "Upload media" builds a hidden <input type=file multiple accept=".png,.jpg,.jpeg,.webp,.gif,.heif,.heic,.mp4,..."> and calls .click() on it. It does NOT use showOpenFilePicker. Hooking HTMLInputElement.prototype.click catches the input without opening the OS dialog; setting files on it (CDP) is accepted: the input is consumed at once.
- The first upload then shows a "Rights to use this image" dialog (Cancel / I agree). Automation must handle that consent, and a person has to approve it.
- The page stays scriptable while the tab is hidden, but Page.captureScreenshot times out, so keep the Flow window visible.

## Update 2026-09-11 (claude-code)

﻿Live probe of Google Flow in Chrome, 2026-09-11, to see if FlowDeck can attach reference images. Tested end to end with Mhidey Empire P001 (4 refs), no generation.

URL
- labs.google/fx/tools/flow now REDIRECTS to https://flow.google.com/ (projects at /project/<uuid>). FlowDeck's manifest and service-worker FLOW_URL still match only https://labs.google/*, so the panel will not mount until both are updated.

PROMPT BOX (aria-labels are stable hooks)
- "Add ingredients to the prompt box" (+), "Agent", "Settings trigger" (model, aspect, count, e.g. "Nano Banana 2 crop_portrait x4"), "Start generation" (arrow_forward), "Clear prompt".
- Each attached reference shows as img[alt="Ingredient image"] with a cancel button aria-label="Ingredient". Count those to verify attachments.

UPLOAD
- "+" opens the dialog "Add assets to the project": project combobox, category filter, "Search assets", "Upload media", and listbox "Asset list" of button[role=option].asset-item rows labelled with the ORIGINAL FILENAME (e.g. 01-product-front.png).
- "Upload media" builds a hidden <input type=file multiple accept=".png,.jpg,.jpeg,.webp,.gif,.heif,.heic,.mp4,..."> and calls .click(). It does not use showOpenFilePicker. Hooking HTMLInputElement.prototype.click catches the input with no OS dialog; setting files on it (CDP) is accepted and 4 files upload in one go.
- Every upload batch shows a "Rights to use this image" dialog (Cancel / I agree); Cancel discards the upload. It needs a human yes.

ATTACHING (single-select, one image per round trip)
- Compact layout (small viewport): clicking an option ADDS it to the prompt immediately and closes the picker. Reopen "+" for the next one.
- Wide layout (~1700px): clicking an option only previews it (class asset-item-active, aria-selected stays "false"), and an "Add to prompt" button adds it.
- Options already attached are HIDDEN from the list, so "remaining options" is a free progress check.
- Loop that worked: + -> click option by filename -> repeat; then check the Ingredient image count equals the ref count.

ENVIRONMENT GOTCHAS
- The page stays scriptable while document.hidden is true, but Page.captureScreenshot times out, and the viewport can flip between 1707x932 and 397x217, which breaks coordinate clicks. Accessibility-ref clicks keep working, so a FlowDeck actuator should find elements from the DOM each time, never use cached coordinates.
- claude-in-chrome file_upload only reads session-allowed folders; copy refs to the scratchpad first.
- javascript_tool output containing image URLs with query strings is BLOCKED; compare URLs in-page and return names or booleans.

## Update 2026-09-11 (claude-code)

﻿Live probe of Google Flow in Chrome, 2026-09-11, to see if FlowDeck can attach reference images and save results. Tested end to end with Mhidey Empire P001: 4 refs, 1 generation, Nano Banana Pro x4.

URL
- labs.google/fx/tools/flow now REDIRECTS to https://flow.google.com/ (projects at /project/<uuid>). FlowDeck's manifest and service-worker FLOW_URL still match only https://labs.google/*, so the panel will not mount until both are updated.

PROMPT BOX (aria-labels are stable hooks)
- "Add ingredients to the prompt box" (+), "Agent", "Settings trigger", "Start generation", "Clear prompt".
- Each attached reference shows as img[alt="Ingredient image"] with a cancel button aria-label="Ingredient".
- Settings pane: radio groups Image/Video, 16:9 4:3 1:1 3:4 9:16, x1..x4, plus a "Select model family" menu (Nano Banana Pro / Nano Banana 2 / Nano Banana 2 Lite) and a line "Generating will use N credits" (0 for both NB2 and NB Pro on this account).

UPLOAD
- "+" opens the dialog "Add assets to the project" with listbox "Asset list" of button[role=option].asset-item rows labelled with the ORIGINAL FILENAME.
- "Upload media" builds a hidden <input type=file multiple accept=".png,.jpg,..."> and calls .click(); no showOpenFilePicker. Hook HTMLInputElement.prototype.click to catch it without an OS dialog; setting files via CDP works (4 at once).
- Every upload batch shows "Rights to use this image" (Cancel / I agree). Cancel discards the upload. It needs a human yes.

ATTACHING (single-select, one image per round trip)
- Compact layout: clicking an option ADDS it and closes the picker. Wide layout: clicking only previews (class asset-item-active; aria-selected stays "false"); an "Add to prompt" button adds it.
- Attached options are HIDDEN from the list, which gives a free progress check.

GENERATE AND CAPTURE
- Submitting clears BOTH the text and the ingredients, so references must be re-attached for every prompt.
- Progress shows as "NN%" text on 4 placeholder tiles (15% at 3s, 48% at 43s, done by ~100s for NB Pro x4).
- Results: 4 img alt="Tile displaying a user's image", https host flow-content.google, image/jpeg 896x1200 at 3:4, ~450-560 KB. In-page fetch() returns 200 with the same 896x1200 bytes, IDENTICAL in dimensions and size range to the operator's manual Flow downloads, so capture Strategy A (fetch the tile URL) is full resolution. Open item (a) is closed.
- Tile buttons: Favorite, "Reuse prompt", "More options".

ENVIRONMENT GOTCHAS
- document.hidden=true tabs: scripts and ref clicks work, but Page.captureScreenshot times out, and a 4,360-char CDP type timed out the renderer for ~45s (the text still landed). Type long prompts in chunks, or keep the tab visible.
- The viewport flips between 1707x932 and 397x217, which breaks coordinate clicks. Find elements from the DOM each time.
- claude-in-chrome file_upload only reads session-allowed folders; copy refs to the scratchpad first. javascript_tool output containing URLs with query strings is BLOCKED.
