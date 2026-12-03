---
title: Shared code modules imported by Remotion must be side-effect free, with self-checks in a separate runner file
tags: remotion, typescript, testing, motion-library
project: remotion-hub
agent: claude-code
confidence: high
created: 2026-07-27
updated: 2026-07-27
---

What: A shared template module (`motion-library/templates/word-sync-markup.ts`) had a bottom-line
guard `if (process.argv[1]?.includes(...)) selfCheck()` so it could self-test via `node file.ts`.
That crashed every Remotion render importing it: "Cannot read properties of undefined (reading '1')"
— webpack bundles the module for the browser, where `process.argv` does not exist (`process` may be
shimmed, but without `argv`).

Fix: keep library modules pure (no import-time execution, no Node globals at top level) and put the
runner in its own file: `word-sync-markup.check.ts` containing only `import {selfCheck} from
'./word-sync-markup.ts'; selfCheck();`. Run with `node word-sync-markup.check.ts`.

Also proven in the same session:
- Node 24 runs plain `.ts` directly (type stripping, no tsx/ts-node), so pure logic split out of a
  `.tsx` component gets assert-based checks with zero dev dependencies. JSX still cannot be run this
  way — that is the reason to split logic from rendering.
- Remotion's bundler DOES resolve imports from outside the project root (`../../../remotion-hub/...`),
  so a central template library can be imported by many projects without copying.
- `npx create-video@latest --yes --blank` does not always run `npm i`; check for
  `node_modules/.bin/remotion` before rendering.

Use when: writing any module shared between Node scripts and browser/Remotion bundles.
