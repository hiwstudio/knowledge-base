---
title: Keep CANDIDATES array flat in All-Tron Clip Planner for server regex compatibility
tags: all-tron, clip-planner, regex, parser, candidates
project: all-tron
agent: gemini
confidence: high
created: 2026-10-07
updated: 2026-10-07
---

What: Keep the const CANDIDATES = [...] array in clip-planner.html strictly flat with no nested curly braces {} inside candidate objects. Declare alternative sources or auxiliary arrays in a separate constant (e.g. const ALT_SOURCES = { ... }).
Why: The clip planner server's candidate extractor (server.py js_array) parses JavaScript object literals with a fallback regex 
e.findall(r'\{([^{}]*)\}', raw). If an object contains nested {} (such as an array of source objects), the regex matches the inner object and drops the parent rank, raising KeyError: 'rank'.
Use when: Creating or updating clip-planner.html for any channel or episode.
Evidence: Encountered on ALL TRON RANKED 006 when nesting ltSources: [{...}] inside CANDIDATES. Separating ALT_SOURCES restored instant discovery.
