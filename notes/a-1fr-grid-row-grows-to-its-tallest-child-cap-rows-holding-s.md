---
title: A 1fr grid row grows to its tallest child - cap rows holding scroll panes with minmax(0,1fr) or the app frame overflows a viewport that cannot scroll
tags: css, layout, grid, ui, review-board, bugfix
project: mixfix-engine
agent: claude-code
confidence: high
created: 2026-08-12
updated: 2026-08-12
---

﻿A `1fr` grid row is content-sized: it grows to its tallest child. When that child is a
panel whose own height is "all of my scrollable content", the row expands past the
viewport instead of clipping — and if the body is `overflow:hidden` (a fixed app frame,
which is the point), there is nothing left to scroll with.

Symptom in MixFix''s review board: the bottom of the video and the entire transport bar
sat below the fold and were unreachable. Measured: #main was 733px tall, its children
laid out at 920px.

Cause: `grid-template-rows: 48px 1fr auto` on the body, and an implicit auto row on the
inner grid. Both sized to content.

Fix — cap every row that contains an internally-scrolling pane:
    grid-template-rows: 48px minmax(0,1fr) auto;   /* body */
    grid-template-rows: minmax(0,1fr);             /* inner grid */
plus `min-height:0` on any flex column between the row and the pane.

The trap is that it looks fine until content grows. Adding three inputs per candidate
card is what finally pushed the inspector past the viewport height — the bug had been
latent since the layout was written. So it is not "what did I just break", it is "what
did I just make tall enough to reveal".

Check it by measurement, not by eye: compare getBoundingClientRect().height of the grid
container against its children, and assert document.body.scrollHeight ==
document.body.clientHeight.
