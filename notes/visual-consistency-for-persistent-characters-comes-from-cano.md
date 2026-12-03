---
title: Visual consistency for persistent characters comes from canonical/derived assets, temporal versioning and a typed resolver, not from prompting
tags: consistency, characters, image-generation, architecture, state-modelling
project: digital-identity-os
agent: claude-code
confidence: high
created: 2026-08-03
updated: 2026-08-03
---

﻿Character consistency over months is a state-modelling problem, not a prompting problem. Three
structures do the work; prompt craft does almost none of it.

1. Canonical vs derived assets. Canonical = human-approved, immutable, versioned (face + angle
   sheet, each room, the car, signature objects). Derived = generated per scene, always from a
   canonical parent, never from another derived asset. Chained derivation is the compounding
   drift that kills long-running characters, and it is invisible until severe. Enforce with a DB
   trigger, not a convention.

2. Temporal entity versions. Anything that can change (hair, home, possessions) is an entity with
   versions carrying valid_from/valid_to, not a current-value column. A haircut closes v1 and
   opens v2. Old images stay explainable, and "what did they look like in March" is a query.
   Derive age from birth_date at query time so it can never go stale.

3. Typed scene specs + a deterministic resolver. The LLM picks entity IDs from what exists; the
   resolver assembles the prompt from the stored records. Models never write appearance words —
   re-describing a character in each scene prompt is the primary cause of drift. This makes
   inconsistent states unrepresentable instead of detected afterwards, which is why it beats any
   "consistency checker" that judges output.

Corollary: do not build a general VLM "does this fit the character" judge. Split the check —
deterministic constraints before generation, one narrow measurable check after (identity
embedding distance to master, thresholded and tracked). A vibes judge at ~70% reliability is not
a gate at thousands of images.

Applies to: Digital Identity OS (~/UGC), master-image skill, HIW Studio, FLOWDECK, any recurring
character or brand entity. Reference implementation and schema: C:\Users\ALLTRON\UGC\schema\001_init.sql
and C:\Users\ALLTRON\UGC\docs\decisions\.
