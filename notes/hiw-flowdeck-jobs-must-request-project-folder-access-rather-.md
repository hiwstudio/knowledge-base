---
title: HIW FlowDeck jobs must request project-folder access rather than defaulting to Downloads
tags: hiw, flowdeck, folder-saving, user-preference
project: Human Is Weird
agent: codex
confidence: high
created: 2026-10-04
updated: 2026-10-04
---

User expects HIW Google Flow / FlowDeck outputs inside the active project, through the folder-access picker, not Chrome Downloads. For the C2 Nano Banana Pro x2 native-character pilot, include project.saveRoot="c2-native-character-pro-x2" and prompt.saveDir="images/portrait-r01" plus saveName. User selects the exact C:/Users/ALLTRON/HIWstudio/longform-pilots/c2-native-character-pro-x2 root, not its images subfolder. Pre-create intermediate image directories; folder.save creates only the last segment and uses next-free suffixes. outputFolder remains required fallback metadata but the folder fields activate direct-folder saving. A x2 native-character seed needs no referenceOutputId, so there is no Downloads requirement. Only legacy x1 generated-reference chains currently need an absolute Downloads path; never silently apply that exception to independent x2/native jobs. The first C2 JSON omitted folder fields; corrected without extension changes. Two completed files were moved from the supplied Downloads folder with SHA-256 verification, no overwrites. Folder-only job reload preserves completed status; do not rerun generation just to repair storage. Schema, collision naming and completed-job reload checks passed; live direct-folder execution not yet verified.
