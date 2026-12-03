---
title: A scrolling timeline inside a CSS grid/flex shell inflates the grid track to its full content width unless the scroller has contain:inline-size (overflow:hidden on an ancestor silently masks the bug)
tags: css, grid, flexbox, timeline, layout, gotcha, editor-ui
project: cutlab
agent: claude-code
confidence: high
created: 2026-09-11
updated: 2026-09-11
---

Found 2026-09-11 building the CutLab interface-concept prototypes (docs/ui-concepts).

Symptom: two of four editor shells rendered wider than their fixed 1440px stage — an
inspector panel was pushed off-screen and a side panel got overlapped by the preview —
while the other two shells with the SAME shared timeline looked fine.

Cause: the timeline scroller (.tl-scroll, overflow-x:auto) holds an inner strip whose
width = duration * px/sec (~1700px). A scroll container's *automatic minimum* is 0, but
its ancestors that are NOT scroll containers still take a content-based min-content
size, so a grid item wrapping the timeline contributed ~1700px to an implicit `auto`
grid column. min-width:0 on the grid item was not enough (the inflation came from a
deeper non-scrolling wrapper). The two "working" shells only worked because a wrapper
happened to have overflow:hidden, which made it a scroll container.

Fix (once, at the widget): `.tl-scroll{flex:1;min-width:0;contain:inline-size}` —
inline-size containment makes the scroller's intrinsic width ignore its content.
Belt-and-braces alternative: explicit `grid-template-columns:minmax(0,1fr)` on every
shell grid. Same fix for any horizontally scrolling strip (scene cards, filmstrips).

Also: a rAF loop that re-writes identical inline styles every frame (playhead
transform, meter levels) is wasted style invalidation — cache the last value and
write only on change.
