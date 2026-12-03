---
title: FlowDeck jobs for Mhidey products: one flowdeck.json per product folder plus generated combined files, and reloading the extension means reloading the job file
tags: flowdeck, job-files, mhidey-empire, workflow
project: mhidey-empire
agent: claude-code
confidence: high
created: 2026-09-11
updated: 2026-09-12
---

﻿Mhidey Empire, 2026-09-11. How the FlowDeck job files are laid out for 68 product folders.

- EVERY product folder holds its own flowdeck.json (both prompts for that product, project name "mhidey-P016"). Load one file, run one product. make_product_folder.py calls flowdeck_job.write_product_job(folder), so new products ship with one.
- Combined runs: `py flowdeck_job.py combined --from P016 --kind floating --out flowdeck-remaining.json` writes one file that runs many products back to back. --from is an inclusive product-ID filter, --only takes explicit ids, --kind picks model / floating.
- interPromptDelayMs is 10000 (the operator wants 10-20s between prompts); timeoutMs 300000, because Nano Banana Pro x4 takes ~100s.
- Loading a per-product file after a different one triggers FlowDeck's "A different job is on disk. Replace it?" confirm, because the project names differ. Expected, not an error.
- node flowdeck/test/validate_job.js <job.json> runs the panel's own schema validation plus an existence check on every reference path. Use it before handing a file to the operator.
- Job state lives in the extension, not the file: after reloading the extension you must Load JSON again, not just Resume. A job stored by an older version keeps the older project fields (that is why a run still saved to Downloads after the saveRoot feature shipped).

## Update 2026-09-11 (claude-code)

﻿Mhidey Empire, 2026-09-11. How the FlowDeck job files are laid out for 68 product folders.

- EVERY product folder holds its own flowdeck.json (both prompts for that product, project name "mhidey-P016"). Load one file, run one product. make_product_folder.py calls flowdeck_job.write_product_job(folder), so new products ship with one.
- Combined runs: `py flowdeck_job.py combined --from P016 --kind floating --parts 3` writes flowdeck-remaining-1/-2/-3.json, each its own FlowDeck job (distinct project name) so they run in any order. --from is an inclusive product-ID filter, --only takes explicit ids, --kind picks model / floating, --parts splits into near-equal groups (53 -> 18/18/17) to keep one run short.
- interPromptDelayMs is 10000 (the operator wants 10-20s between prompts); timeoutMs 300000, because Nano Banana Pro x4 takes ~100s.
- Loading a different job file triggers FlowDeck's "A different job is on disk. Replace it?" confirm, because the project names differ. Expected, not an error.
- node flowdeck/test/validate_job.js <job.json> runs the panel's own schema validation plus an existence check on every reference path. Use it before handing a file to the operator.
- Job state lives in the extension, not the file: after reloading the extension you must Load JSON again, not just Resume. A job stored by an older version keeps the older project fields (that is why a run still saved to Downloads after the saveRoot feature shipped).
- Status 2026-09-11: P001-P015 done by hand; the remaining files cover P016-P068, floating only.

## Update 2026-09-12 (claude-code)

﻿Mhidey Empire, 2026-09-11 (status updated 2026-09-12). How the FlowDeck job files are laid out for 68 product folders.

- EVERY product folder holds its own flowdeck.json (both prompts for that product, project name "mhidey-P016"). Load one file, run one product. make_product_folder.py calls flowdeck_job.write_product_job(folder), so new products ship with one.
- Combined runs: `py flowdeck_job.py combined --from P016 --kind floating --parts 3` writes flowdeck-remaining-1/-2/-3.json, each its own FlowDeck job (distinct project name) so they run in any order. --from is an inclusive product-ID filter, --only takes explicit ids, --kind picks model / floating, --parts splits into near-equal groups (53 -> 18/18/17) to keep one run short.
- interPromptDelayMs is 10000 (the operator wants 10-20s between prompts); timeoutMs 300000, because Nano Banana Pro x4 takes ~100s.
- Loading a different job file triggers FlowDeck's "A different job is on disk. Replace it?" confirm, because the project names differ. Expected, not an error. Re-using the SAME project name reconciles instead: prompts missing from the new file are archived, so a shortened re-run file continues cleanly.
- node flowdeck/test/validate_job.js <job.json> runs the panel's own schema validation plus an existence check on every reference path. Use it before handing a file to the operator.
- Job state lives in the extension, not the file: after reloading the extension you must Load JSON again, not just Resume. A job stored by an older version keeps the older project fields (that is why a run still saved to Downloads after the saveRoot feature shipped).
- Progress 2026-09-12: floating images done for P001-P064 (P001-P015 by hand, P016-P064 via FlowDeck). P064 landed only 3 of 4 images, so that prompt was cut off. flowdeck-remaining-3.json now covers P065-P068 only; parts 1 and 2 were deleted once finished.
- Counting results per product (results/floating-*) is the reliable way to see what a run really finished; do that before trusting a remembered stopping point.
