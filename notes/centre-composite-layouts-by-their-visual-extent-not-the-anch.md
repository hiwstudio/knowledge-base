---
title: Centre composite layouts by their visual extent, not the anchor element's box
tags: layout, motion-library, remotion, css
project: remotion-hub
agent: claude-code
confidence: high
created: 2026-07-29
updated: 2026-07-29
---

What: In the Floating UI Card template a stack of cards is sized to the FRONT card, with the
back cards absolutely positioned and offset (up/right) so they overhang that box. Centring the
container therefore centred the front card, while the visible cluster sat low-left in frame —
looked like a layout bug, was actually correct centring of the wrong thing.

Fix: compute the overhang and shift the group by half of it.

    stackExtent(items) -> { dx: maxAbsDx/2 * signX, dy: maxAbsDy/2 * signY }
    // group translate: `${-extent.dx}px ${-extent.dy}px` (fold any drift into the same translate)

Generalises: any composite whose children overhang the container it is centred by — stacked
cards, badge/notification overlays, shadows or glows drawn outside bounds, rotated elements
whose bounding box grows — is centred by its anchor, not by what the eye sees. Centre by extent.

Related trap in the same component: entrance scale and depth scale must be multiplied into one
`scale`, not applied on nested wrappers, or the two animations fight.

Caught by rendering a frame and looking at it. A self-check on the layout function alone would
not have found it — the numbers were all individually correct.
