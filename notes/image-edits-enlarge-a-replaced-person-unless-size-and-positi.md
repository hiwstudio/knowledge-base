---
title: Image edits enlarge a replaced person unless size and position are locked to the source plate
tags: image, character-swap, imagine
project: tiktok_swap_1
agent: grok
confidence: high
created: 2026-10-09
updated: 2026-10-09
---

When swapping a person into an existing photo with image_edit, the model pulls the subject into a larger portrait even if the source is a wide environmental shot. Pass the original photo first and state that the person stays the same size and position in frame. A looser keep-the-scene prompt preserves the location but changes scale and pose.
