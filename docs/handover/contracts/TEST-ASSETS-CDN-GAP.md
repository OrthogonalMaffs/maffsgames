# TEST-ASSETS-CDN-GAP (cloud, 28 Dec 2026)

The brief, verbatim from docs/queue/next.md:

## TEST-ASSETS-CDN-GAP: no check depends on the public KaTeX CDN (lane: cloud; tier: Shared, checks; FIRST for cloud; Project Claude, 28 Dec 2026)

What: docs/todo.md row TEST-ASSETS-CDN-GAP. Some checks open pages with no offline route, so a CDN that does not answer turns any PR's Gate red (#1313, docs only).
Do: search every script that opens a page, list which ones lack `bank_common.offline`, and fix it at that shared layer, not one script at a time. Then add a check that fails a script opening a page without it, with a self-test plant.
Limits: no check gets weaker; pages keep their own CDN links; only scripts/ and the check's registration change.
Files: this item has extract-banks.py and check-banks.py until it merges. Home: HOME-NIGHT 4 touches both, so take HOME-NIGHT 5 before 4 if this is still open.
Done when: with the CDN blocked, the scripts on the list still pass, the plant is caught, and the todo row is trimmed.
After it: SCREEN-READER's next batch. Pages that need an announcer wait for announce.js (#1305); say so in the claim.

## Contract

TASK: No check's browser depends on the public KaTeX CDN, and a new script cannot bring the dependency back.
ROOT CAUSE: the pinned KaTeX copy reached a page only if the script that opened it asked (bank_common.offline()).
CLASS CHECK: yes. The same gap in many scripts, and the missing safety is in how every script starts a browser: fixed in bank_common.
EXACT CHANGE: bank_common, on import, gives every new browser context the pinned KaTeX and starts Chromium unable to resolve cdn.jsdelivr.net; each script that imports Playwright without bank_common gains that import; test-offline-routes.py refuses one that does not, with plants.
DO NOT TOUCH: pages and their CDN links; what any check asserts; Google Fonts and every other host; Gate workflow files.
SUCCESS CONDITION: with the CDN blocked the scripts pass; the plant is caught; the todo row is trimmed; the Gate is green.
STOP IF: a check only passes by reaching the CDN, or would have to assert less.
