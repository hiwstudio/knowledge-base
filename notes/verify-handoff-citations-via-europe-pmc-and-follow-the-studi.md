---
title: Verify handoff citations via Europe PMC and follow the studio-projects production layout for HIW long-form research episodes
tags: hiw, studio, research, citations, long-form, production-os
project: human-is-weird
agent: gemini
confidence: high
created: 2026-11-01
updated: 2026-11-01
---

What: For a HIW Studio long-form episode, build studio-projects/<id>/production/ with dated -r01 files (project.yaml, research-and-claims, story-outline, script json/md via an export script, voiceover txt, packaging, reconciliation) and verify handoff-supplied citations against Europe PMC/PMC before using them.
Why: The newest long-form convention lives in studio-projects/life-figured-out-01, not longform-pilots or stick-hiw/projects. In PROOS-20261101-HIW-001 the handoff mis-attributed DOI 10.1038/s41586-021-03335-3 (Hajdinjak et al. 2021, not Prufer) and dated Sumer et al. 2024 (issue year 2025). Europe PMC REST (ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:<doi>&resultType=core&format=json) returns authors, abstract and year even when nature.com blocks scripted fetches.
Use when: Any research-backed HIW or channel script; any Production OS packet that lists starting sources. Also: stick-hiw style guide limits prehistoric settings to occasional origin beats, so a prehistoric long-form needs a modern frame plus a documented per-episode exception, never a style-file edit. Do not run stick:new before voice exists (voiceover-first).
Evidence: 2026-11-01 Did Neanderthals Think We Were Weird? checkpoint; episode folder C:/Users/ALLTRON/HIWstudio/studio-projects/did-neanderthals-think-we-were-weird-01.
