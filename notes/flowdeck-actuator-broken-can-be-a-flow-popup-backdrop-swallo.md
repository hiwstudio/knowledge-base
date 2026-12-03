---
title: FlowDeck 'actuator broken' can be a Flow popup backdrop swallowing coordinate clicks, not a selector change
tags: actuator, debugging, flowdeck, google-flow, popup
project: HIWstudio
agent: claude-code
confidence: high
created: 2026-11-24
updated: 2026-11-24
---

What: On 2026-11-24 a FlowDeck image job paused with "actuator broken" although every selector still matched live Flow. Flow had opened a multi-page "What's new" (Flow Agent) dialog with a cdk-overlay blurred backdrop. FlowDeck clicks by CDP coordinates, so each click hit the backdrop and the asset picker never opened.
Fix: image FlowDeck 0.4.6 and FLOWDECK VIDEO 1.0.8 check document.elementFromPoint at the click target and pause with the popup's name. Image selfCheck also refuses to run when the prompt-box Flow Agent spark switch is on (its icon text is spark_off when off). Dismissing the popup requires clicking through its pages with the arrow; Escape does not close it, and Get started stays disabled until the last page.
Use when: FlowDeck reports actuator broken / control unavailable. First check elementFromPoint over Add ingredients / Start generation before editing selectors.js.
Also: video flow.test.js (1/19) and panel.test.js (2/3) already failed in owner-confirmed 1.0.6. The fake DOM is stale, so those failures are not evidence of a regression. worker.test needed submissionToken/resultId after 1.0.7 scoped recovery.

## Update 2026-11-24 (claude-code)

What: On 2026-11-24 a FlowDeck image job paused with "actuator broken" although every selector still matched live Flow. Flow's multi-page "What's new" (Flow Agent) dialog had put a cdk-overlay backdrop over the page, so CDP coordinate clicks hit the backdrop.
Fix: image 0.4.7 / video 1.0.9 check document.elementFromPoint before each click and pause with the popup's name. Image selfCheck also blocks when the Flow Agent spark switch is on (its icon text is spark_off when off).
Gotcha (0.4.6 false positive): with an empty prompt, Start generation is disabled with pointer-events:none, so elementFromPoint returns its own wrapper FLOW-GENERATE-ICON-BUTTON. An ancestor of the target is never a cover; only a non-ancestor overlay counts.
Dismissing the popup: click through its pages with the arrow; Escape does nothing, and Get started stays disabled until the last page.
Also: video flow.test.js (1/19) and panel.test.js (2/3) already failed in owner-confirmed 1.0.6 because the fake DOM is stale, so those failures are not a regression signal.
