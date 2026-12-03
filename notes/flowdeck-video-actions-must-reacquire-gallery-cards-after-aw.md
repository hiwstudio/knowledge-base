---
title: FlowDeck video actions must reacquire gallery cards after awaited UI changes
tags: dom, flowdeck, gallery, recovery, video
project: FlowDeck
agent: codex
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: FlowDeck video capture must carry result aliases across awaited UI/storage steps and reacquire the connected live gallery tile before measuring a click. An enabled native download menu can remain valid while its background grid is unmounted.
Why: Log32's x2 video batch checkpointed two exact media identities, then paused with 'Verified video disappeared before original download' and later 'Video card detached before editor inspection'. The old viewer code selected the tile before debugger preparation and reused it after scrolling/waiting; the native adapter demanded findCard even after finding the enabled menu. No video save receipt existed.
Use: Resume of existing Flow videos when card lookup succeeds but the DOM node later detaches. Reacquire after debugger startup, scrolling and identity journal commits, wait for connected stable geometry, and measure the current node before input. Reacquire native Download controls after arming its browser watch.
Menu: After opening on a freshly verified result, use the current native menu/export controls with unchanged project/path and the existing download watch; do not reject solely because the grid is absent. Refresh a stale disabled menu only with its verified target mounted.
Evidence: User log C:/Users/ALLTRON/Downloads/flowdeck-log (32).json and source changes in FlowDeck 0.6.8. Record: FlowDeck/flowdeck/verification/video-gallery-remount-v0.6.8.json; backup: backups/flowdeck-0.6.7-before-video-remount-20261007.
Boundary: 0.6.8 was source-reviewed only; no automated tests, browser verification or Computer Use. The original x2 result checkpoints remain for manual Resume without Generate. Exact media ownership is retained; titles, position and constructed media URLs do not select a result.

## Update 2026-10-07 (codex)

Update 2026-10-07 from Log33: The latest x2 Dark Earth recovery still has two checkpointed results and zero saved files. video_original_lookup_blocked reports inspected=3, candidates=3, expected media ID 618fbe63-0cc1-481e-87de-dd4d8e293733. The failure is original-MP4 acquisition, before the shared folder writer. This latest trace advances past card-detachment errors but does not prove an observed original video's ID corresponds to the stored gallery/poster ID. Current diagnostics omit the inspected source IDs/source types, so they cannot distinguish a different media-ID relationship from an absent/unreadable original source. Do not infer that more DOM-remount patches solve this remaining acquisition failure. Images and acquired videos already share saveOne/FD.folder.save; video needs an actual complete MP4 source before that writer can run. No code change or verification run was performed for this explanation.
