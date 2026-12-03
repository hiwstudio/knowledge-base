---
title: FlowDeck nested save paths must be prepared before generation
tags: flowdeck, folders, images, recovery, save
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-06
updated: 2026-10-07
---

What: FlowDeck must create every segment of a validated nested saveDir and prepare output folders before generation. Creating only the final directory makes otherwise-successful image/video generation fail when a parent is absent.
Why: Log31 recorded three Dark Earth image save failures with NotFoundError. The actual TC006 job requested saveDir flowdeck/images under revision-2026-10-06, whose directory inventory contained only qa. The previous saver called getDirectoryHandle('flowdeck',{create:false}), so writing could never start.
Use: New or revised jobs with nested project output paths. Prepare paths inside the user's selected root, retain next-free filenames, and report the failing stage and root-relative path. A permission grant alone does not prove a moved/deleted handle still exists.
Recovery: After image detection, persist plain result sources, captured blobs and per-output write receipts; pause capture/save failure and Resume existing results. A closed file without its receipt is recovered by the journaled byte hash. Commit IndexedDB prompt transactions before continuing to file writes; prevent SAVE_FAILED without a checkpoint from silently regenerating.
Evidence: C:/Users/ALLTRON/Downloads/flowdeck-log (31).json; Throughcut TC006 flowdeck-images.json; expected root filesystem inspection; source changes in FlowDeck 0.6.7 and independent static review. Detailed record: FlowDeck/flowdeck/verification/image-folder-save-v0.6.7.json.
Boundary: New code was source-reviewed without automated tests or browser verification. Log31's older failed images have no durable source checkpoint and require manual Flow saving to preserve exact results; Retry failed generates again. Chosen-folder recovery uses cached bytes, while Downloads still depends on stored source URL availability.

## Update 2026-10-07 (codex)

Update 2026-10-07: The user's log32 provides live acceptance of the 0.6.7 nested-folder image fix. TC006-Dark-Earth-images reached session_end with four completed prompts and seven image_saved receipts under flowdeck/images. Read-only filesystem inspection found all seven JPGs, with sizes exactly matching the logged bytes. Folder creation and normal image saving are now confirmed for this job. The subsequent x2 video failure occurred before acquisition at stale/detached gallery nodes and is a separate adapter issue. Evidence: FlowDeck/flowdeck/verification/video-gallery-remount-v0.6.8.json. No Computer Use or automated tests were performed for this follow-up inspection.
