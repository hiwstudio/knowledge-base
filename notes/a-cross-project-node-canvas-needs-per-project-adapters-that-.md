---
title: A cross-project node canvas needs per-project adapters that declare capabilities, and edge-dragging gated by what an edge actually means
tags: architecture, node-graph, ui, adapters, grid
project: grid
agent: claude-code
confidence: high
created: 2026-08-04
updated: 2026-08-04
---

GRID (`C:\Users\ALLTRON\node-production-os`, `py grid.py`, port 8770) is the node canvas for every
project on this machine. Lessons that generalise:

**Do not defer "edge dragging" as one feature.** Drawing and dragging an edge is trivial. Making a
dragged edge change execution is not. Split by what an edge MEANS in that graph:
- map graphs (authored, nothing behind them) — drag everything, that IS the product;
- data graphs (edges are real rows like `parent_id` / `parent_asset_id`) — an edge is data, so
  dragging is a column write, not an engine rewrite;
- run graphs (edges are a pipeline's stage order) — dragging is a lie until stages take their
  inputs from the graph instead of by convention.
Deferring all three because one is hard under-delivers by a wide margin.

**Adapters declare capabilities; the server gates on them.** Each adapter exposes
`caps ⊆ {connect, create, params, rerun, files}`. The UI renders only declared powers AND the POST
handler re-checks them, so a read-only project cannot be talked into an edit from the browser. The
UI check alone is not a control.

**Respect a project's own rules over canvas convenience.** Digital Identity OS forbids overwriting
canonical assets and requires new entity *versions* with valid_from/valid_to. No canvas drag can
honour that, so its adapter is read-only and opens SQLite with `file:...?mode=ro` — the connection
itself refuses writes, not merely the code paths. Its graph is still worth having: 85 nodes, 84
edges, 22 of them true asset lineage.

**GRID owns layout, adapters own content.** Node positions live in GRID's own `grid.db`, keyed by
(source, graph_id, node_id) — never in the project's database. That is exactly what lets a strictly
read-only project be arranged freely on the canvas.

**Hit-test geometrically, never with `elementFromPoint`.** During a connect-drag the ghost wire and
the node's own children sit above the drop target, so DOM layering returns the wrong element
precisely when it matters. Convert the pointer to world coordinates and test against node boxes.
Bonus: it is testable without a real viewport, which matters because a hidden browser pane reports
a 0x0 viewport and every `getBoundingClientRect` returns zeros.

**One missing project must not break the app.** Adapters import their project lazily and report
`available() -> (False, why)`; the rail shows them greyed out while every other project keeps working.
