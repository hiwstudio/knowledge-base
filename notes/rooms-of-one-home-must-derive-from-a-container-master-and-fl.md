---
title: Rooms of one home must derive from a container master, and floor plans must be authored rather than generated
tags: environments, image-generation, consistency, architecture, diagrams
project: digital-identity-os
agent: claude-code
confidence: high
created: 2026-08-07
updated: 2026-08-07
---

﻿A character's rooms are not independent subjects. Generate a kitchen, a bedroom and a bathroom from
text and you get three different apartments — different tiles, different plaster, different windows.
The fix is a two-level entity hierarchy, and it is worth building before any room is generated.

1. The container gets a master first. One image of the flat's empty shell: floor, walls, cornice,
   window profile, daylight. This is the material identity and nothing else is decided yet.
2. Each room's master DERIVES from the container's master, not from text. In schema terms: if an
   entity has a parent_id and that parent already has a canonical master, a `master` request
   switches from intent=generate to intent=derive with the parent's asset as reference. Rooms
   inherit materials for free.
3. The derive prompt must say SAME APARTMENT, DIFFERENT ROOM explicitly, and must name a distinct
   camera setup per room. Without it the model treats the reference as the subject and returns the
   same room redecorated — the first attempt produced a bedroom and a living room that were the
   same space with a bed swapped for a sofa.

Corollary that cost a run: floor plans and any diagram with labels must be AUTHORED, not generated.
Six generated plans of one flat produced, variously, LIVING ROOM twice, two bathrooms, `CORIDOR`,
`BALKONY`, and a TV in a home whose bible says no TV. Image models draw convincing architectural
plans and cannot render diagram text. Write the SVG by hand, register it through the same asset
pipeline under an `authored` backend (mode=handoff, fulfiller=human) so provenance stays honest.
A map that is confidently wrong is worse than no map, because everything else gets checked against it.

Order that works: layout as text -> container master (gated pick) -> room masters derived from it
(gated picks) -> authored plan matching the text. The plan is then true because the rooms were built
to it, not the reverse.

Reference implementation: C:\Users\ALLTRON\UGC\backends.py (create_request, the parent_id branch).
