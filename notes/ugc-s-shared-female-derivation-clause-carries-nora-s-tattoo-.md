---
title: UGC's shared female derivation clause carries Nora's tattoo unless the prompt is overridden
tags: ugc, identity, prompts, gotcha
project: UGC
agent: codex
confidence: high
created: 2026-10-13
updated: 2026-10-13
---

What: backends.py _SAME_WOMAN includes Nora Vance's bird tattoo on the inner left forearm, and derive_clause selects that clause for every non-male profile.
Why: a profile-specific attribute is hardcoded in a shared female prompt template, so explicit canonical-derived outfit or hairstyle master requests can introduce Nora's tattoo into Lesley Wallace, whose stored body entity says no tattoos.
Use when: generating reference-conditioned masters for another female profile. Compose an explicit prompt from that profile's stored entity records and body constraints until the shared template is made profile-aware. Do not modify approved references or can_derive to hide the mismatch.
Evidence: inspected backends.py _SAME_WOMAN and derive_clause during Lesley's 2026-10-13 setup; documented the caveat in profiles/lesley-wallace/README.md. Initial fresh face generation does not use that derivation clause.
