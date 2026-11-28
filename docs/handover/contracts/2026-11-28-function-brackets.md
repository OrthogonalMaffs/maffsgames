FUNCTION-BRACKETS (Project Claude, Sat 28 Nov 2026 19:30; checked against main 87ee5bf)
Jon, 27 Nov 2026, 21:37: "the argument of the trig functions to be in brackets. a small thing but it makes me feel better"; 21:38: "Id like it to be the standard approach always please. even if it's a job that has to cover multiple games."
RECOMMENDED: Claude Code, Opus 5.5, effort high. A notation rule across about 17 files, every answer's dataset.val among them, a lint check, canon.
LANE: home. SEND: now (alongside INITIALS-STANDARD in the cloud lane; no shared files except /updates/index.html, so whichever merges second merges main in first). First commit carries TODO-RULINGS's close-out (AGENTS.md): #945 squash-merged as c0345f5 by merge-pr.py; record its last line from that session (expected form "main c0345f5 run 46131242450: GREEN"); main's runs on c0345f5: check-site 46131242450, phone-fit-full 46131242487, pages 46131242382, each success, first attempt. Move docs/handover/contracts/2026-11-28-todo-rulings.md to docs/history/contracts/. Save this contract verbatim as docs/handover/contracts/2026-11-28-function-brackets.md in the same commit.
TIER: Medium (merge on green).

TASK: Make "a function's argument is always in round brackets" the site's notation rule: sin(4x), cos(θ), tan(30°), sin²(x), sin⁻¹(x), ln(2x), log(50), log₂(8); apply it to every page and bank; and hold it with a check.

ROOT CAUSE (shown on 87ee5bf; counts by Project Claude's rough scan for a function name followed by its argument without a bracket, a few false positives among them; recount with your own check):
- These files write function arguments without brackets: games/log-laws (≈244), trig-identity-duel (≈211), integration-duel (≈108), differentiation-duel (≈85), its-a-sine (≈43), growth-and-decay (≈34), force-resolver (≈23), formula-unlocked (≈10), cast-away (≈9), core-maths-paper2c (≈9), matrix-crunch (≈8), proof-builder (≈4), when-will-i-use-this/index.html (≈4), complex-converter (≈2), graph-transformer (≈2), moments-master (≈2); also check data/uses.json and every generator under tools/. E.g. "\sin 30°" (trig-identity-duel), "\ln 2" (growth-and-decay), "\log a + \log b" (log-laws).
- games/d-by-dx-why is already bracketed (D-BY-DX-POLISH, #941; its bank tools/d-by-dx-why/bank.py prints sha256 f9ddc279…): the new check must pass on it with no change.
- "sin 4x" can be read as (sin 4)x; Jon wants the bracket everywhere. No rule in canon §7.1.1 (docs/canon.md:883) and no check holds it.

CLASS CHECK: A class: one notation choice repeated across about 17 files with no shared rule or check. The fix is the rule in canon §7.1.1 plus a site-wide check that fails CI on an unbracketed function argument, and every file brought to it; not a fix to one game.

EXACT CHANGE:
1. First commit: the close-out and contract save in the LANE line above.
2. The rule (canon §7.1.1, a short paragraph with examples): every function name (sin, cos, tan, sec, cosec/csc, cot, their powers sin^2, their inverses sin^-1 and arcsin, ln, log, log_b, exp) is followed by its argument in round brackets, in every question, option, answer, working line, hint, table, label and caption, including single letters and angles: \sin(\theta), \sin(30^\circ), \sin^2(x), \sin^{-1}(0.5), \ln(x), \log_{2}(8). \left( \right) when the argument is tall (a fraction). A function named in prose as a word ("the sin key", "press ln") is not maths and is untouched.
3. Every file in ROOT CAUSE brought to the rule. Where an answer's TeX changes, its option and its dataset.val change together (answers are matched by dataset.val), so marking is unchanged; where a bank is generated, change the generator's TeX writer, not its output by hand, and record the new digest in the game's verifier. Where a verifier re-renders TeX itself, update its renderer to the rule. Where a 6 P's bank (schools/assets/six-ps/*.json) is generated from a changed game, regenerate it with scripts/gen-six-ps.py --write --only <topic> and commit it; never hand-edit it.
4. A check in CI: extend scripts/check-katex-pages.py (already in CI; name the change in the report): no KaTeX string on any page or in any bank or data file has a function name followed by an argument without "(" or "\left(". Plants, each must FAIL: "\sin 4x"; "\sin\theta"; "\ln 2"; "\log_{2} 8"; "\sin^2 x". Its allow-list for prose uses, each with a reason, if any. If the check can only be added by a new script needing CI registration (scripts/ci-*, a Gate file), STOP IF.
5. Count before and after per file in the report; zero after, the check green.
6. /updates/: one line (maths now always brackets a function's argument: sin(4x), ln(2x)). docs/handover/home.md entry.
7. Merge on green: python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600, run from main's checkout (merge main in and re-run the Gate if main moves first). Record its last line and main's run IDs in home.md.

DO NOT TOUCH:
- What any question asks, any answer's value, any bank's order or count, any game's marking logic, any typed-answer parser (if one accepts "sin x" typed by a student, STOP IF).
- games/d-by-dx-why and tools/d-by-dx-why (already done); leaderboard keys, analytics events, stored local data.
- games/equatle, games/52dle, games/prime-or-composite and privacy/ (INITIALS-STANDARD, cloud lane, in flight).
- Every workflow; scripts/ci-*; scripts/merge-pr.py.
- No force-push.

SUCCESS CONDITION:
- Every function argument on the site is bracketed; the check and its five plants run in CI; every game's verifier passes with its updated digest or renderer; every page's KaTeX renders (check-katex-pages.py green); any regenerated 6 P's bank matches gen-six-ps.py.
- Canon §7.1.1 states the rule; /updates/ line; merged with merge-pr.py, main green; last line and main's run IDs in home.md.

STOP IF:
- A game accepts a typed answer containing a function (for example "sin x") and its parser would need changing: list it; leave its typed input alone.
- A bracket would change an expression's meaning anywhere (for example a product written as "\sin x \cos x" where the brackets are not obvious): list each case with its proposed form before changing it.
- The check needs a new Gate file (scripts/ci-*, a workflow) rather than an extension of check-katex-pages.py: report it.
- The change runs past one PR's reasonable size (the Gate's per-job limits): report and propose a split by game group; do not split on your own.
- A check still fails after your second fix (standing rule).
- main is red when you come to merge: report it; do not use --override.
- merge-pr.py cannot reach GitHub or refuses for a reason other than freshness: report its output; do not merge another way.
