---
title: Test HIW identity with a project-scoped Google Flow Character before scaling image generation
tags: character-consistency, flow, flowdeck, hiw, prompting
project: Human Is Weird
agent: codex
confidence: high
created: 2026-10-02
updated: 2026-10-04
---

Google Flow named Characters are project-scoped assets that should be created in a fresh project, named, and invoked in subsequent prompts with @CharacterName. FlowDeck's current JSON runner only attaches local image references and prompts, so validate Flow-native identity directly in Flow before planning any FlowDeck integration. Use a three-still identity/style checkpoint before scaling production; native character references reduce repeated identity inference but do not eliminate visual drift, so retain an explicit side-by-side acceptance gate.

## Update 2026-10-02 (codex)

What: The first saved-native-Mara three-scene test produced recognizable, clean doodle images, but still showed reference-to-scene face/hair silhouette and relative clip-size variation; native Character reuse is not a production-quality guarantee.
Use when: Approving a HIW image batch. Apply the strict visual gate before scaling, preserve versions, and distinguish camera/expression changes from actual design changes.
Evidence: HIWstudio/longform-pilots/b4-conversation-rehearsal/production/native-character-review-v1.md reviews kitchen, door and cafe exports against the saved full-body reference.
Workflow update: FlowDeck 0.4.0 now supports native Character selection through schemaVersion 3; earlier wording that it only handles local image refs is superseded. Image files confirm output, but a stale log cannot confirm the native ingredient attachment path; verify native_character_attached in a fresh run log before attributing improvements to native conditioning.

## Update 2026-10-04 (codex)

Update 2026-10-04: Nano Banana Pro x2 with saved native Theo passed a controlled same-angle background-only checkpoint in C2. Both kitchen images visually preserve master face, jaw, eye spacing, curved nose, inner-ear line, hair silhouette, rust sweatshirt/dark collar and framing. Files are 1376x768 and already present in the configured project images/setting-r01 folder; no agent move this run. Read-only sampled face ROI differences average about 2.3/255 versus the approved portrait; this supports visual inspection but is not an automated identity classifier. Result is 2/2 for one backdrop change, not proof of expression/body/angle or episode-scale consistency. Keep portrait 01/native Theo as identity authority. Use setting 01 as a separately labelled scene edit/layout target for a next eyebrows-and-mouth-only expression pair, with native Theo also attached. FlowDeck's attachReferences supports mixed local Image and native Character ingredients and checks both counts before submit. Native generated-reference chaining is not needed for these x2 folder jobs. All three project jobs pass the installed schema and a read-only C2 preflight; negative controls catch absent saveRoot and flowProjectId. No fresh run log received, so no claim of cold-start or automatic attachment-event reliability.
