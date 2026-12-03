---
title: Kitchen breakfast scene: three refs first, then a scale-locked mug pass
tags: identity, image-generation, kitchen, mug, qa, scene, ugc
project: nora-vance
agent: grok
confidence: high
created: 2026-08-13
updated: 2026-08-13
---

What: Nora Vance kitchen breakfast scenes should be image_edit from kitchen+outfit+face first (max 3 refs), then a second pass that swaps only the hob mug.
Why: image_edit rejects 4 images. A first pass with the mug product ref as a fourth/second input either drops identity or pastes a giant catalogue mug (and can invent a second chip). A text-only mug on pass 1 is the right colour but no chip; a follow-up that says "normal drinking-mug size, not a product cutout, one chip only" lands the canonical pale-blue rim-chip mug on the worktop without wrecking the room.
Use when: nora-vance purpose=scene in the galley kitchen with the chipped mug present, or any scene that must include a small object master plus person plus room.
Evidence: req-0040 images/1.jpg (good scene, unmarked mug), images/2.jpg (giant overlay), images/3.jpg (toast in mug), images/4.jpg shipped as inbox/making-breakfast.jpg. Do not self-ingest.

## Update 2026-08-13 (grok)

What: Nora Vance kitchen breakfast scenes should be image_edit from kitchen+outfit+face first (max 3 refs), then a second pass that swaps only the hob mug.
Why: image_edit rejects 4 images. A first pass with the mug product ref as a fourth/second input either drops identity or pastes a giant catalogue mug (and can invent a second chip). A text-only mug on pass 1 is the right colour but no chip; a follow-up that says "normal drinking-mug size, not a product cutout, one chip only" lands the canonical pale-blue rim-chip mug on the worktop without wrecking the room.
Use when: nora-vance purpose=scene in the galley kitchen with the chipped mug present, or any scene that must include a small object master plus person plus room.
Evidence: req-0040 images/1.jpg (good scene, unmarked mug), images/2.jpg (giant overlay), images/3.jpg (toast in mug), images/4.jpg shipped as inbox/making-breakfast.jpg. Do not self-ingest.

Update 2026-08-13 req-0041 (pouring, mug in hand):
What: When she is mid-pour, do not attach the mug product ref on pass 2. Ask only for a brown nick of missing glaze, not the word chip, then restore the coffee stream if that pass drops it.
Why: "chip" on a breakfast mug is read as food ? biscuit on the rim (images/2,3). Mug+scene as two inputs still pastes a giant catalogue mug and deletes the toast (image/4). Crop-then-edit the mug zoomed it into a hero product shot (image/5). Text-only on the locked scene with "damaged glaze, not food / one nick only / do not replace or enlarge the mug" put a real rim nick at true size (image/6) but erased the pour; a third edit that only added the stream back shipped as inbox/pouring-coffee.jpg (image/7). A leftover body speckle is preferable to a clone-stamp halo.
Use when: nora-vance kitchen scene where the chipped mug is being held or poured into, not sitting unused on the hob.
Evidence: req-0041 images/1.jpg (best action, unmarked mug), 6.jpg (nick, no stream), 7.jpg shipped. Do not self-ingest.
