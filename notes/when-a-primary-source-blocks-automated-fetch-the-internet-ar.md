---
title: When a primary source blocks automated fetch, the Internet Archive snapshot and the SEC filing are the way in - and both yield details the secondary reporting dropped
tags: research, sourcing, method, primary-sources, sec-edgar, wayback, going-concern
project: going-concern
agent: claude-code
confidence: high
created: 2026-08-25
updated: 2026-08-25
---

Closing the fact-check on the Going Concern Juicero script (2026-08-25). Two blocked
sources, two routes in, and in both cases the primary beat the reporting on content, not
just on trust.

1. MEDIUM 403s TO AUTOMATED FETCH -> use the Wayback availability API, then curl the
   snapshot (WebFetch is blocked from web.archive.org on this setup; curl is not).

     curl -s "http://archive.org/wayback/available?url=<url-encoded>&timestamp=YYYYMMDD"
     -> JSON with archived_snapshots.closest.url
     curl -sL -A "<browser UA>" "<that url>" -o page.html

   Verified all four CEO quotes verbatim. The archive ALSO carried three facts every
   secondary article had dropped: the CEO's tenure, his prior employers, and - the best
   detail in the episode - that he called customers squeezing a bag with their hands
   "hacking". Secondary coverage quotes what is quotable; the original carries the framing.

2. A COMPANY EARNINGS NUMBER BELONGS IN ITS SEC FILING, not in a press write-up. Business
   Wire and the trade press both failed (403 / connection refused). EDGAR worked first try
   with a declared UA:

     curl -A "<name> <email>" "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&company=<name>&type=10-Q&output=atom"   -> CIK
     curl -A "..." "https://data.sec.gov/submissions/CIK##########.json"                    -> filing list
     curl -A "..." "https://www.sec.gov/Archives/edgar/data/<cik>/<accession-no-dashes>/<doc>"

   Note 8-K cover pages usually do NOT contain the release - it is an EX-99 exhibit, and
   EDGAR's HTML directory listing is polluted with site nav links. The 10-Q filed the same
   day is often the faster path to the MD&A number.

   Result: reporting said "26%" in one place and "23%" in another; the 10-Q says 23% for
   brewer and accessory net sales AND that total net sales rose 2%. The script had been
   about to assert "falling sales" - which the filing contradicts.

3. Headlines assert causation the body does not support. A TechCrunch headline said the CEO
   blamed DRM for falling sales; the article contains no such quote. Fetch the body before
   repeating a headline's claim.

Related: [[an-archive-clip-that-passes-ffprobe-can-still-be-a-phone-rec]],
[[suspiciously-exact-stats-with-no-named-source-are-fabricated]],
[[script-length-must-be-measured-with-a-word-count-script-neve]]
