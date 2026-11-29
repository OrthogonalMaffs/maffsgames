# Handover: home lane

**Queue (cross-lane facts; never archived)**

- PHONE-SCROLL (Small; Project Claude, 10 Nov 05:55, Amendments 1-3): merged as a594c8f (#721) under Jon's one-off ruling of 10 Nov 07:05; main run 42772678182 GREEN (89/89 jobs; phone-fit-full 42772678203 green). Entry below.

- DOCS-BUNDLE (Docs; Project Claude, 9 Nov 19:10, Amendments 1-2): merged as 10d3167.

- WHOSE-SIDE: the cloud lane owns the game until stage 5; timer-policy.md's line is `docs/todo.md` row WHOSE-SIDE-TIMER-LINE. DONE lines moved to docs/history/handover-home-archive.md, 8 Nov.

- One lane at a time: AGENTS.md, Lane ownership (rule e, BACKLOG-ONE).

- DONE queue: docs/history/handover-home-archive.md

- how-many-parts: `docs/todo.md` row HOW-MANY-PARTS-FRACTION (§3)

- Cloud owns Gate files and docs/handover/cloud.md; home does not edit them. GATE-FIX #634 merged as 16c40530; incorporated here by merge dd370c69. GATE-RESUME #630–#632 and root-image removal #633 are merged.

## 2026-11-29 (home): END-TASK-KEEP (end-task.py copies a worktree's costly ignored outputs, data/audit/ and dist-packs/, out before it removes the worktree)

Claude Code (home lane), worktree `~/mg-end-task-keep`, branch `claude/end-task-keep`. The contract is at `docs/handover/contracts/2026-11-29-end-task-keep.md` (verbatim). Shared tier: stops at Gate green for Project Claude's review and Jon's "merge".

- **Close-out of ANSWER-AUDIT-RUN (#951), each confirmed from GitHub Actions:** merged 29 Nov as 4732e35 (squash) by merge-pr.py, which ended "main 4732e35 run 46288309063: GREEN" (the first attempt was refused: main had gained faa4304, so main was merged in and the Gate re-run). PR head cdbfa6d9: check-site 46286175918 and phone-fit-full 46286175928, both success. Main on 4732e35: check-site 46288309063, phone-fit-full 46288309050 and the pages build 46288308736, each success, first attempt. Its contract moved to `docs/history/contracts/2026-11-29-answer-audit-run.md`. Its end-task deleted the run's raw results with the worktree (`data/audit/` is ignored): the fault this task fixes.
- **`scripts/end-task.py`:** KEEP = ("data/audit/", "dist-packs/") and `keep_outputs(wt, branch, keep_root)`: it lists the worktree's ignored files with `git ls-files --others --ignored --exclude-standard -z`, copies those under a KEEP entry to `~/maffs-kept/<date>-<branch, "/" as "-">/` at their own paths ("-2", "-3" if the folder exists), and checks each copy's size. `end_task()` calls it after the registered processes are stopped and before the first removal step; a failure prints "REFUSED: could not keep <path>: <reason>" and "Nothing was deleted." and returns 1. `plan()` and the removal steps are unchanged.
- **Self-test:** the four cases of the contract, plus the premise that the planted files leave the worktree "clean" and the folder's name and "-2" suffix: 25 checks, all pass in WSL and on Windows (Python and git from Git Bash), so `git ls-files` lists the planted ignored files on both. `scripts/bg.py --selftest` passes.
- **Docs:** the contract's sentence in AGENTS.md's end-task bullet (AGENTS.md 13,269 to 13,413 bytes) and after canon §4's refusal paragraph.
- **Decided, for review:** `keep_outputs()` returns a third value, the count per KEEP entry, so that `end_task()` can print one "kept" line per entry as 2b asks; each line names the entry's folder inside the kept folder. Nothing is made under `~/maffs-kept` when there is nothing to keep.
- **Next:** Gate green, then Project Claude's review and Jon's "merge"; then merge-pr.py from the primary, and end-task from origin/main's new copy (its "kept" lines reported; none expected).
- **/updates/:** none (internal).

Record: agent Claude Code; wall 0:30; review cycles 0; amendments 0; usage n/a.

## 2026-11-29 (home): ANSWER-AUDIT-RUN (the answer audit run over its 21 games on Jon's API credit; the report committed for Project Claude to triage)

Claude Code (home lane), worktree `~/mg-answer-audit-run`, branch `claude/answer-audit-run`. The contract is at `docs/handover/contracts/2026-11-29-answer-audit-run.md` (verbatim).

- **Close-out of FUNCTION-BRACKETS-FIT (#949), each confirmed from GitHub Actions:** merged 29 Nov as a75cbbe (squash) by main's merge-pr.py from the primary checkout under Jon's one-off override of 29 Nov 2026 (main was red from #948, the fault this PR fixed), which ended "main a75cbbe run 46247121678: GREEN". PR head c809640b: check-site 46190540953 and phone-fit-full 46190540961, both success. Main on a75cbbe: check-site 46247121678, phone-fit-full 46247121717 and the pages build 46247121221, each success, first attempt. It had no contract file to move.
- **Dry run:** 1,263 to send (16 Nov: 1,228; coordinate-geometry-dash is now 80), 137 not audited (need their figure: angle-ace 85, normal-navigator 47, core-maths-paper1 4, core-maths-paper2a 1); pass 1 estimated $13.06, pass 2 at most $51.39.
- **Pilot (surd-simplifier):** 100 sent, 95 agree, 5 resolved, 0 disagree, 0 unclear, 0 error; $0.15.
- **All 21:** 1,263 sent, 1,253 agree, 10 resolved, **0 disagree, 0 unclear, 0 error**. Resolved (Sonnet differed, Opus agreed with the key): surd-simplifier 6, fermi-lab 2, binomial-blaster 1, screening-room 1; every other game agreed on all it sent (binomial-blaster 100, coordinate-geometry-dash 80, core-maths-paper1 32, 2a 35, 2b 36, 2c 36, curling-friction 76, fermi-lab 65, force-resolver 72, log-laws 45, moments-master 69, partial-fractions-duel 50, probability-paradox 38, proportion-blaster 100, screening-room 70, standard-form-blitz 100, surd-simplifier 100, trig-identity-duel 99, truth-buster 60).
- **Tokens and cost:** pass 1 (claude-sonnet-5-5) 530,218 in, 169,576 out, $1.38; pass 2 (claude-opus-5-5, 10 requests) 4,356 in, 4,837 out, $0.06; $1.44. Credit used with the pilot: $1.59 of $100 (it expires 6 Dec 2026). Replies averaged 134 output tokens, not the 2,000 the estimate assumes.
- **Report:** `docs/audits/answer-audit-2026-11-29.md`, committed as the script wrote it (its title still says "pilot"). Row ANSWER-AUDIT-RUN now holds the triage; the run steps moved to `docs/history/todo-done.md`. The key was never read, printed or committed; raw results stay in `data/audit/` (gitignored).
- **For Project Claude:** the report does not list pass 2's RESOLVED items, so the 10 are listed in the PR body (the 6 in surd-simplifier are options equal in value to the key but not simplified, such as \sqrt{16} beside 4, where Sonnet named several letters). Seen in passing: screening-room core 14 shows "(10%)" in its own question text, and that is its answer.
- **/updates/:** none (internal).

Record: agent Claude Code; wall 0:40; review cycles 0; amendments 0; usage n/a.

## 2026-11-28 (home): FUNCTION-BRACKETS-FIT (main red after FUNCTION-BRACKETS: Cast Away's Stage 3 questions back above the fold at 320 x 568)

Claude Code (home lane), worktree `~/mg-fb-fit`, branch `claude/function-brackets-fit`. PR #949. No contract: the fix of a fault FUNCTION-BRACKETS put on main (standing rule: main red is fixed first).

- **Close-out of FUNCTION-BRACKETS (#948), each confirmed from GitHub Actions:** merged 28 Nov as d5a7320 (squash) by main's merge-pr.py from the primary checkout, which ended "main d5a7320 run 46188233755: RED: Content verifiers 15, Gate (every job passed)". PR head 1545f496 (main's #947 merged in): check-site 46186575581 and phone-fit-full 46186575450, both success. Main on d5a7320: check-site 46188233755 failure (Content verifiers 15), phone-fit-full 46188233761 and the pages build 46188233375 success. Its contract moves to `docs/history/contracts/2026-11-28-function-brackets.md` here.
- **The fault:** "CAST Away" failed on main's push run: "320x568 stage 3 q2 (s3|tan|-t3|le): the answer controls end at 534, below the fold at 528". With "tan(x) = " bracketed, the longest Stage 3 questions (a negative surd or fraction, 16 of the pool) wrap onto a third line at 320 px. The verifier deals a random session, so neither the PR's run nor the local run met one; main's did.
- **Measured** with `CA.ui.preview` over every pool question of all four stages at the verifier's sizes: on main before #948 the worst at 320 x 568 was 521 (fold 528); after #948, 16 questions at 533 to 534; with this fix, 520.7. 375 x 667, 390 x 844, 1366 x 768, 1280 x 720 and Aa 375 x 667 / 390 x 844 all inside their folds, before and after.
- **The fix (`games/cast-away/index.html`):** under 420 px wide the question's maths is 1em, not 1.08em (the text around it is unchanged). Also one more argument built at run time, bracketed: "sin(x) is never more than 1" (Stage 4's impossible feedback), which neither the survey nor the check can see (the name is a variable).
- `scripts/verify-cast-away.py` passes; the function-bracket check reads 0 in 376 files.
- **/updates/:** none (the screen is as it was before #948 on small phones).
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:20; review cycles 0; amendments 0; usage n/a.

## 2026-11-28 (home): FUNCTION-BRACKETS (a function's argument is always in round brackets: the rule in canon, every page and bank brought to it, a check that holds it)

Claude Code (home lane), worktree `~/mg-function-brackets`, branch `claude/function-brackets`. PR #948. The contract is at `docs/history/contracts/2026-11-28-function-brackets.md` (verbatim).

- **Close-out of TODO-RULINGS (#945), each confirmed from GitHub Actions:** merged 28 Nov as c0345f5 (squash) by main's merge-pr.py from the primary checkout, which ended "main c0345f5 run 46131242450: GREEN". PR head bd49ae82: check-site 46129822570 and phone-fit-full 46129822550, both success. Main on c0345f5: check-site 46131242450, phone-fit-full 46131242487 and the pages build 46131242382, each success, first attempt. Its contract moved to `docs/history/contracts/2026-11-28-todo-rulings.md`.
- **The rule:** canon §7.1.1 states it (Jon, 27 Nov 2026): sin(4x), sin(θ), sin(30°), sin²(x), sin⁻¹(0.5), ln(2x), log(50), log₂(8); `\left( \right)` round a fraction; a function named as a word is left alone.
- **The check:** `scripts/check-katex-pages.py` (CI line "KaTeX on load", run with and without `--selftest`) now also reads every tracked page, game, room, data file and bank generator (376 files) before loading pages, and fails a TeX function name followed by an argument without "(" or "\left(". Five plants (`\sin 4x`, `\sin\theta`, `\ln 2`, `\log_{2} 8`, `\sin^2 x`) must fail and five bracketed forms pass, in markup and as JS strings, on every run. FB_ALLOW holds one entry (a code comment in trig-identity-duel naming `\csc`). No Gate file changed. games/d-by-dx-why passes unchanged.
- **Counts by the check, main 87ee5bf → this branch:** 912 → 0 in 20 files: log-laws 268, trig-identity-duel 259, integration-duel 108, differentiation-duel 82, its-a-sine 41, force-resolver 40, growth-and-decay 34, proof-builder 11, formula-unlocked 10, when-will-i-use-this/trigonometry 10, core-maths-paper2c 9, when-will-i-use-this/route/engineering 9, matrix-crunch 7, cast-away 6, moments-master 5, data/uses.json 4, when-will-i-use-this/index 4, complex-converter 3, graph-transformer 1, when-will-i-use-this/route/protective-services 1. Built at run time, so not in that count, and bracketed by hand: its-a-sine's sine and cosine rule working (14), log-laws' Solve TeX writer, cast-away's equation, whose-side-are-you-on's ratio labels (3).
- **How:** a rewriter that brackets only an argument whose extent is unambiguous (a number, an angle, one or two letters with a coefficient, a Greek letter, `|...|`, a fraction, a brace group); every one of its 221 distinct rewrites read by eye. No bracket changes a meaning (`\ln x^2` → `\ln(x^2)`, `\ln e^3` → `\ln(e^3)`; `\ln|x|` → `\ln(|x|)`). Options and keys are rewritten by the same rule, so every `dataset.val` still equals its key; no typed answer reads a function. "When will I use this?": `data/uses.json`'s plain text (sin(10°), cos(θ)) and its pages rebuilt by `scripts/build-uses.py`.
- **Verifiers brought to the rule:** the TeX they match or plant in log-laws, trig-identity-duel, integration-duel, complex-converter, force-resolver, formula-unlocked, proof-builder, cast-away (its build contract's three walkthrough titles, now bracketed) and whose-side-are-you-on (its rule reader); force-resolver's four reviewed-key pins re-recorded (brackets only). Every changed game's verifier passes locally (16), as do check-banks --ci (the ledger exactly), extract-banks, check-uses --check/--static/--selftest, check-dash-minus, check-text-writes; gen-six-ps --write --only change-subject (from formula-unlocked) regenerates byte-identical.
- **Found, not in this contract (plain text, not TeX):** about 360 unbracketed plain-text uses in about 22 student-facing files, e.g. the 6 P's trigonometry bank's worked lines ("cos θ = 7.7/8", 60), Equation Builder's tiles ("tan34°", 54; they are answer tokens), the explanation text in differentiation-duel (52) and integration-duel (36), spot-the-error (25), trig-identity-duel's contexts (25), force-resolver (16), graph-transformer's labels (12, also its lookup keys), cast-away's description and data/games.json. The rule covers them; the check reads TeX only. A follow-up contract is proposed (each needs its own care: tiles and keys are marking, the 6 P's bank is generated, games.json feeds the search titles); data/dfe-gcse-parts.json is the DfE's own text and stays.
- **/updates/:** one line, 28 Nov 2026.
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:52; review cycles 0; amendments 0; usage n/a.

## 2026-11-28 (home): TODO-RULINGS (Jon's rulings on TODO-AUDIT's 35 STALE? items applied to docs/todo.md; three rows corrected)

Claude Code (home lane), worktree `~/mg-todo-rulings`, branch `claude/todo-rulings`. PR #945. The contract is at `docs/history/contracts/2026-11-28-todo-rulings.md` (verbatim).

- **Close-out of TODO-AUDIT (#944), each confirmed from GitHub Actions:** merged 28 Nov as 9072d16 (squash) by main's merge-pr.py from the primary checkout, which ended "main 9072d16 run 46128288170: GREEN". The first Gate (head f5caf612: check-site 46125369409, phone-fit-full 46125369349, both success) was refused because main gained c5d9d70 (3-GON-LINE-UP-BUILD); main was merged in. PR head 7f060ad9: check-site 46126859607 and phone-fit-full 46126859615, both success. Main on 9072d16: check-site 46128288170, phone-fit-full 46128288177 and the pages build 46128287938, each success. Its contract moved to `docs/history/contracts/2026-11-28-todo-audit.md`.
- **Totals:** `docs/todo.md` 101,535 bytes before, 87,803 after (13,732 moved; 19,717 under TODO_LIMIT). Of the 35: 32 closed (31 items moved whole, and the constant-100 part of item 1), 3 kept with Jon's change (items 6, 8, 15; item 15's idea line folded into NUMBER-BONDS). 3 rows corrected (GRAPH-SKETCHER-REDESIGN, CGD-PHONE-LONG, 3.21).
- **`docs/history/todo-done.md`:** "## Closed by Jon's rulings on TODO-AUDIT (28 Nov 2026)" holds each moved item word for word with its "Closed by Jon" line, and each changed row as it stood. `scripts/check-todo-trim.py --base origin/main` passes (20 row IDs moved whole, 7 rewritten, 109 sentences and cells each found verbatim); `check-context-size.py` passes.
- **FOLD-COMPONENTS:** the four branches' names and full SHAs are in the todo-done entry; each matched the audit's SHA and was last committed on 27 Oct 2026. Deleted from the remote after this branch was pushed: `claude/fold-options-v2`, `claude/fold-figures-v2`, `claude/fold-canon`, `claude/fold-publish`. Nothing else deleted (`claude/fold-options` and `claude/fold-figures` are not this row's and stay).
- **The keypad recount (step 4)** matched the contract: exactly the 11 named load `schools/assets/keypad.js` and the other 11 do not.
- **Three readings, for Project Claude to confirm:** (1) items 24 and 27: START-SIDEWAYS-GATE gained one sentence from each, word for word, under its old name (the 11-game exception; "only once a shared compact start screen exists"). (2) Item 28: §4 item 37 already ends "Owner: home lane, its own contract.", so no owner line was added. (3) Item 1: with only the constant-100 part cut, the line reads "`chart-interrogator` Its Level 4 key is `l4`, not `level4`."
- **References left pointing at closed items (rows not named by the contract, so not touched):** row 3.9 ("in the order of the subsection ... directly below"; the subsection now holds only its rulings and the right-answer rule); row 3.12 ("§3.9's batches of three", "§3.9's Group 3 batch order"); EVERYDAY-MAFFS ("Separate from WHEN-WILL-I-USE-THIS"); and six `tier1_phone_overflow` entries in `scripts/checker-allowlist.json` tagged "§3.9 batch N".
- **`docs/audits/todo-audit-2026-11-28.md`:** the one line under "For Jon"; nothing else.
- **/updates/:** none (internal work).
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:40; review cycles 0; amendments 0; usage n/a.

## 2026-11-28 (home): TODO-AUDIT (every item in docs/todo.md checked against main: finished and duplicated items moved out with evidence, stale ones listed for Jon)

Claude Code (home lane), worktree `~/mg-todo-audit`, branch `claude/todo-audit`. PR #944. The contract is at `docs/history/contracts/2026-11-28-todo-audit.md` (verbatim).

- **Close-out of TODO-SEARCH-DEMAND (#942), each confirmed from GitHub Actions:** merged 28 Nov as a0c6f53 (squash) by main's merge-pr.py, which ended "main a0c6f53 run 46095376807: GREEN". PR head 59cd56a2: check-site 46093722219 and phone-fit-full 46093722236, both success. Main on a0c6f53: check-site 46095376807, phone-fit-full 46095376824 and the pages build 46095376554, each success. Its contract moved to `docs/history/contracts/2026-11-27-todo-search-demand.md`.
- **The audit:** 259 items (every table row, every §4 item, every bullet and paragraph of the prose sections), each with one verdict and its evidence in `docs/audits/todo-audit-2026-11-28.md`. Checked on main abb9b605.
- **Totals:** `docs/todo.md` 106,470 bytes before, 101,535 after (4,935 moved; 5,985 under TODO_LIMIT). DONE 5 items (3,283 bytes); PART DONE 4 (302); DUPLICATE 2 (439); OWED 213 (911 bytes of history clauses cut from 10 rows that stay); STALE? 35 (nothing moved).
- **Moved whole (DONE):** §1's index of closed rows; §3.9's "Seen while reading" (the nine games' wrong-answer timers); §4 item 2 (§7.6 Group B and the floor); §4 item 46 (ESCAPE-COUNT-SOURCE); the parked GA4 inline-gtag line. **DUPLICATE:** §5's bank growth for four games (two done, two in their LEDGER rows); §6's spec-map spot-check (row 3.1's own cell). **PART DONE:** §3.9's rulings (1) and (3); §4 item 12's DONE clause; row 3.21 and §4 item 17 are half done but nothing could be cut without rewording.
- **`docs/history/todo-done.md`:** "## Closed by TODO-AUDIT (28 Nov 2026)" holds each piece word for word with its evidence line, and each cut row as it stood. `scripts/check-todo-trim.py --base origin/main` passes: no ID or sentence lost.
- **For Jon, 35 STALE? items** (the report's own section, one line each with keep or close): the parked 27 Oct queue items, §3.9's order and Aa paragraphs, rows the code has moved past (3.20, WHEN-WILL-I-USE-THIS, FOLD-COMPONENTS), local-check items since check-changed stopped being run, and reviews whose counts no longer hold. His rulings come back as a follow-up contract.
- **Found, not recorded (STOP IF 1, nothing added):** row CGD-PHONE-LONG waits for PHONE-FIT-ALL-ITEMS, which has no row.
- **For Project Claude:** wording inside rows that stay has drifted (counts, line numbers; GRAPH-SKETCHER-REDESIGN says the shared calculator has no sin or cos, and it has had them since 9 Oct). Not changed: it would reword owed text. Listed under "Seen while auditing".
- **Why so little moved:** most of the file is genuinely owed. The 43 LEDGER rows match `data/check-ledger.json` entry for entry, and the earlier trims had already taken the finished rows.
- **/updates/:** none (internal work).
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:30; review cycles 0; amendments 0; usage n/a.

## 2026-11-28 (home): TODO-SEARCH-DEMAND (the 27 Nov search-log findings, 3-gon Line-up and the Level 3 full-release plan in the backlog; two Events-sheet tasks closed; canon's ticker line; todo.md trimmed)

Claude Code (home lane), worktree `~/mg-todo-search-demand`, branch `claude/todo-search-demand`. PR #942. The contract is at `docs/history/contracts/2026-11-27-todo-search-demand.md` (verbatim). The first commit closed out D-BY-DX-POLISH.

- **`docs/todo.md`:** rows 3-GON-LINE-UP, SEARCH-DEMAND and L3-FULL-RELEASE after PLOT-MIGRATE, copied from the contract by script; the ideas edits (Venn Diagrams AGAIN?, Not in Pen, Plans and elevations, Whack-a-mole); in §6 the Functional Skills Maths decision in place of "None open", and the two Events-sheet manual tasks gone. Every "before" line was on main as quoted.
- **`docs/history/todo-done.md`:** "## Part closed by TODO-SEARCH-DEMAND (27 Nov 2026)" holds the two manual tasks, each with its answer line, the "None open" line, and every trimmed part word for word.
- **`docs/canon.md` line 3335:** the ticker reads the latest 50 and shows the newest 20 from games with a portal card. Nothing else in canon changed.
- **The trim:** 107,496 bytes before; 109,932 with the new text; 106,470 now, 1,050 under TODO_LIMIT. Finished rows and parts verified on main 4ae47558 came to 2,281 bytes (15 moves; the PR lists each with its evidence), 1,155 short of the headroom. The rest is 1,181 bytes of notes of where a row came from ("Moved from cloud.md's Queue ...", "... live pointers", "... §6 (TODO-TIDY)"), taken out of 30 rows: history, not owed work. **For Project Claude to rule if that reading is wrong:** by finished work alone the file would have been 131 bytes over its limit and the contract's STOP IF (1) would apply.
- **Left in place, finished state unclear** (listed in the PR): §5's bank growth for four games (two now pass B4); §6's Spot the Error and New Shapes reviews; WHEN-WILL-I-USE-THIS's owner cell; CHECK-CHANGED-ONE-RUN (superseded, not finished); §4 item 14; LARGE-SCREEN-LAYER's and LOCAL-CHECKS's finished descriptions; §1's index paragraph.
- **Also seen:** the contract's SUCCESS CONDITION says four moved lines; steps 2 and 3 name three, and three moved.
- **/updates/:** none (internal work).
- **Run IDs and the merge:** in the next home contract's first commit, as usual (AGENTS.md, close-outs).

Record: agent Claude Code; wall 0:15; review cycles 0; amendments 0; usage n/a.

