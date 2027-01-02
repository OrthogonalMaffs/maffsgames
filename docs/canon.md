# MaffsGames — Canonical Data Document

*Source of truth for platform facts. Update here first — except the per-game roster, which lives in `docs/rules/game-roster.md`. See below.*

Each section carries its own date; git log is the record.

> **Repository history.** This repository started fresh on 2 Oct 2026. Any commit hash or PR number
> from before then, here or in `CLAUDE.md` and `docs/todo.md`, refers to
> `OrthogonalMaffs/maffsgames-archive` (archived, read-only). The 25 Sep warning that stood here, about
> the unmerged branch `claude/wizardly-gauss-uxv4v4`, is resolved: it was merged on 24-25 Sep with both
> sides kept (todo, "Done") and `MIN_QUESTIONS_FOR_LEADERBOARD` no longer exists anywhere in the code.

**What is authoritative where.** This document is the source of truth for platform facts — IDs, policies, structure, curriculum coverage, the escape rooms and the backlog. It deliberately does **not** hold the per-game table: that is `docs/rules/game-roster.md`, which is maintained and has all 93 rows with descriptions. Canon carried its own 60-row copy until 8 September 2026, by which point it was 33 games behind. Do not reintroduce a second roster here — see §4.

| **Property** | **Value** |
| --- | --- |
| Live site | maffsgames.co.uk |
| Repository | github.com/OrthogonalMaffs/maffsgames |
| GA4 Measurement ID | G-992JLHLP2D |
| Sheets Endpoint | Google Apps Script (see docs/apps-script-endpoint.js) |
| Contact | contact@maffsgames.co.uk |
| Total games | **No count is kept here (§7.5.3): the games are `docs/rules/game-roster.md`'s listed sections, and the one listed item that is not a game, The 6 P's, is in `data/games.json` "pages"** (27 Oct 2026, contract SIX-PS-LAUNCH, Jon: `/the-6-ps/` is a page, not a game under `games/`, so it has no roster row; it is listed through `data/games.json` "pages", the portal's GCSE section, the sitemap, a pinned featured card on /essentials/ (`schools/assets/featured.js`, data `schools/assets/featured-items.json`: a second featured item is a data entry), /updates/, and a homepage-only "100 games" sash that ends itself on 10 Nov 2026 (`schools/assets/launch-sash.js`, `scripts/check-launch-sash.py`)). Listings since 8 Oct: (30 Oct 2026: i-found-a-mark and who-ate-all-the-pies listed on Jon's approval; 24 Oct 2026: `squared-squirrel` listed on Jon's approval; 23 Oct 2026, contract TAKE-A-WALK-LIST: `take-a-walk` listed on Jon's approval; contract HMP-LIST: `how-many-parts` listed on Jon's approval; 9 Oct 2026, contract DOCS-9OCT: `factor-theorem` relisted under SR-21, A-Level only; contract RELIST-SR: `screening-room` relisted under SR-21; 8 Oct, contract RELIST-3: `just-pythag-it-bruv` listed on Jon's approval, `expectation-station` and `truth-buster` relisted under SR-21). Games live at their URL but off the portal are the roster's "Unlisted" section (`glorious-gantt` pending its audit fixes, canon SR-20 and SR-21; the others merged unlisted for Jon to play). `regression-rumble` is **withdrawn** behind a `noindex` holding page pending its data rebuild (todo §1.26). Per-game detail in `docs/rules/game-roster.md` (numbered rows, plus Unlisted and Withdrawn sections). `games/` holds one directory per roster row (the Withdrawn section's `regression-rumble` is a holding page) plus `the-perfect-prank`, the unlisted escape-room prototype, deliberately not on the portal and not in the roster. Because the roster is where `scripts/check-site.py` reads each game's levels, that game is only ever loaded bare; it is recorded under `roster_exceptions` in `scripts/checker-allowlist.json` so the gap is declared rather than silent |
| Escape rooms | Live at `/escape-rooms/`, indexed, in the sitemap and led from the front page. Not counted in the games total. Which rooms are live or withdrawn is §11.1, the only list. Teacher pages stay `noindex` deliberately — they hold every answer. |
| Parent guides | **20 at `/parents/`**, plus the hub: 21 indexed URLs, in the sitemap and linked from the portal footer. Ported from MathsWins on 28 Sep 2026 and corrected again on 29 Sep against Jon's approved wording; the findings are in `docs/audit-parent-guides.md` and the fix-by-fix record is in `docs/migrate-parent-guides.md`. `averages` links Distinctly Average at `?level=ks3`. The section has one template: `parents/guide.css` and `parents/guide.js`, portal theme, adult register (the game theme, §7.5, does not apply -- the reader is the parent). **GCSE tier badge:** one component in `parents/guide.js` (its `TIERS` table, built from bold parts of `data/dfe-gcse-parts.json`) on exactly four guides and their hub cards; partly-Higher guides mark each Higher section in the body. `scripts/verify-parent-guides.py` reads every checked value back from the pages. **`scripts/check-site.py` does not discover these pages**: `build_page_list()` globs `games/` and `escape-rooms/` and otherwise walks a hard-coded list of root pages |

---

# 0. Mission and priorities

## 0.1 The mission
MaffsGames exists to get students through maths.

The priority audience is students working at grades 1–3, and post-16 resitters above all, for whom a grade 4 opens doors that are otherwise shut. The format is fun and low-stakes because these students have usually learned to dread maths, not because they cannot do it. Sites such as Hannah Kettle Maths and Dr Frost serve able students well; MaffsGames is for the students who struggle.

The existing library, KS3 to Level 4, stays live and maintained. New effort goes to the struggling student first.

The gatekeeper is still a teacher, now typically a resit lecturer in an FE college. The test: within seconds of landing, would they trust this and share it?

## 0.2 Priority order

**Build freeze lifted (Jon, 15 Oct 2026).** "We remove the build freeze, we will never build anything new at this rate. The audits don't end, we're in a healthy place so lets start gradually building again, we will continue to push through improvements." The freeze (6 Oct 2026), its six-point exit bar and its exceptions are in `docs/history/build-freeze-2026-10.md`. New builds are governed by SR-30 (§0.3). The register's former exit-bar dashboard is now "Audit progress" (`docs/audits/REGISTER.md`): the same counts, no longer a gate. Glorious Gantt Game (`glorious-gantt`) stays excluded from its points 1, 2, 3 and 5 while it is in the roster's Unlisted section (Jon, 12 and 13 Oct 2026).

When deciding what comes next:

1. **Correctness on live games.** Wrong maths or a broken game, first. A struggling student is the least able to spot a wrong answer.
2. **Jon's own classes.** What his current lessons and assessments need (Level 3 and Level 4 engineering apprentices), built to that need and no further, then maintained. It jumps the queue; once built, it serves every class on that unit. Only Jon knows a task's urgency, and he may reorder any of this list at any time (Jon, 26 Nov 2026).
3. **The core audience: resit and grade 1–3 students.** Their content, including the foundational skills behind it (SR-33), and making it findable by the people who teach it. Primary classes are served here through SR-33's one bank with two looks, because primary skills are the resit crowd's gaps.
4. **Gatekeeper trust.** Anything that makes the portal look less credible to a resit lecturer.
5. **Depth of the existing library.** Question-bank quality and quantity for live games.
6. **Level 4 / Further Maths beyond Jon's classes.** Maintained, not expanded ahead of the above.
7. **New builds for other audiences** (for example 8:53, or a game with a child-only look).

This is the only copy in the repo. The claude.ai Project instructions mirror it; if the two disagree, this one wins.

## 0.3 Standing rulings

Jon's settled precedent, in one citable list (3 Oct 2026). **Before stopping a contract for a
decision, check this list.** If a ruling covers it, apply it and say so in the PR description
("SR-n applied: …"). Stop only for what no ruling covers, or for anything on the "Still stops for
Jon" list below. Where a ruling and a canon section say more, the section has the detail.

| # | Ruling | Date | Source |
|---|---|---|---|
| SR-1 | **Unstated precision.** If a typed answer isn't exact, the question states its precision; the default for a non-money answer is "Give your answer to 1 decimal place." Keys are computed exactly (no floating-point drift) and rounded half up. *Except* a value read from a drawn graph, which keeps §7.1.2's capped band. | 3 Oct 2026 | §7.1.2, §7.1.3; todo §1.36; PR #12 (split-it recipes and speed) |
| SR-2 | **Money** follows §7.1.3 through `MaffsAnswer.money()`: pence answers to exactly 2 d.p.; a whole-pound key needs no .00; a leading £ or € is optional. A typed answer that needs no rounding is marked with `MaffsAnswer.exact()`. | 3 Oct 2026 | §7.1.3; PR #4, PR #12 |
| SR-3 | **A right value in the wrong form** (1250.7; 333.33 when 1 d.p. is asked) gets the format message and is never marked right or wrong: no score, no penalty, no event. `MaffsAnswer.exact()` has no wrong form (nothing was asked to be rounded). | 3 Oct 2026 | §7.1.3; PR #12 |
| SR-4 | **Distractors.** Each comes from a nameable student error. Four distinct options wherever the student chooses from a list; a two-way comparison (Pack A / Pack B) keeps its two. None is equal in value to the key, unless the ask names the form that tells them apart (§7.1). Plain "Simplify" does not name it; "Simplify fully", "in its simplest form" or "in the form …" does (Jon, 29 Nov 2026). Don't reuse one error type across a paper where an alternative exists. | 3 Oct 2026 | §7.1 (B11); §7.1.2; PR #7 (paper1 NI distractors), PR #11 |
| SR-5 | **Comparison questions never tie.** The options differ by at least the smallest unit shown (1p, 0.1, …). Draw from the values that qualify, never a redraw loop (no rejection sampling: §12, "No rejection sampling"; tier 2). | 3 Oct 2026 | PR #12 (split-it Best Value) |
| SR-6 | **Wording, picture and key agree.** Where one disagrees, change it to match the other two. | 3 Oct 2026 | PR #11 (Circle Theorem Spotter Q19) |
| SR-7 | **Tax, NI and student loan figures** in a game are the teaching year's, as in `scripts/uk_rates.py`, and the game is registered in `scripts/check-tax-year.py`. Scripts never restate a rate. | 3 Oct 2026 | §7.1.4; PR #7, PR #8 |
| SR-8 | **When a key changes,** recompute every dependent answer, distractor and worked line. | 3 Oct 2026 | PR #4 (tax-theft), PR #11 |
| SR-9 | **Bugs found outside the task are logged, not fixed,** except a live wrong answer in the same game that one of these rulings fixes: fix it and list it in the PR. | 3 Oct 2026 | todo START (now in `docs/history/todo-done.md`) ("a live bug is never a decision item") |
| SR-10 | **Whole items scale by whole numbers.** A recipe with an ingredient that comes in whole items (eggs) is scaled only by a whole-number factor (×2, ×3). Draw its scale factors from whole numbers only (no redraw loop, SR-5); the game's verifier checks every whole-item amount it scales is a whole number. | 3 Oct 2026 | todo §1.47; split-it's GCSE Pancakes (3.3 eggs) |
| SR-11 | **Age-neutral level labels.** A student-facing level label never names a year group or key stage: "Year 6" becomes "Starter", "KS3" becomes "Foundation"; "GCSE" and every level above it keep their names. Start screens and other student-facing copy carry no year-group or key-stage wording (no "Year 7", "primary", "secondary school", "when your teacher introduces this"). **Level keys never change** (`year6`, `ks3` …): analytics values, leaderboard keys, personal-best keys and the label `firebase-leaderboard.js` stores with a ticker entry stay as they are. A question's own context ("90 Year 9 students") is content, not a label: it is listed for Jon, never changed under this ruling. | 3 Oct 2026 | Jon, 3 Oct 2026 (resit section contract); §7.5; Jon's ruling of 2 Oct 2026 on age wording |
| SR-12 | **Estimation questions are marked by the stated method.** "An estimation question accepts the answer produced by the stated estimation method (e.g. round each value to 1 significant figure, then calculate). Where a value could reasonably round two ways, accept each resulting answer. The exact calculator answer is not the target." Each question states its method. **Marking is an exact match** to the method's answer(s), not a band around it (Jon, 4 Oct 2026). A question whose method is undefined or gives no mental calculation (√2000, ln 1000, 3¹⁰, an undefined φ) is reworded with its own method or removed: content, so Jon's call. First conforming game: `estimation-engine`, rebuilt 6 Oct 2026 (PR #74): 45 GCSE N14 items, each rounding and each estimate marked by exact match through `MaffsAnswer`, the method answers computed by `scripts/verify-estimation-engine.py`; back on `/resit/`. The other estimation games are listed in todo, not yet brought under it. | 4 Oct 2026 | Jon, 4 Oct 2026 (resit safety contract; resit correctness audit, `estimation-engine` F4) |
| SR-13 | **Move-based equation games.** "In move-based equation games, any operation applied to both sides is valid and accepted, except × 0 and ÷ 0, which are blocked with an explanation (× 0 gives 0 = 0, true for every x, so the solution is lost; ÷ 0 is undefined). A valid move that makes the problem harder (introducing fractions or decimals, adding steps, or undoing the previous move) scores full marks and is followed by a nudge towards a neater move; the student chooses whether to continue their way or try the neater one. Equivalent final forms are accepted unless the question specifies the form. Multiplying or dividing by an expression containing the variable can gain or lose solutions; any game offering such moves must handle this explicitly." Where the question does specify the form, SR-3 applies (format message, no score). First games: `linear-equation-solver` (audit decision 3) and `equation-builder` (decision 5: equivalent rearrangements and swapped sides accepted), withdrawn from `/resit/` pending its rebuild. | 4 Oct 2026 | Jon, 4 Oct 2026 (resit correctness audit, decisions 3 and 5) |
| SR-14 | **Sensitive content, three tiers** (Jon, 4 Oct 2026). (a) **Banned everywhere:** death, fatal outcomes, suicide, self-harm, abuse, drowning, violence, family breakdown. (b) **Banned in jokes, silly theories and humour:** everything in (a), plus illness and injury. (c) **Allowed in neutral exam-style contexts:** illness, medical tests, screening, patients, hospitals, phrased as the exam boards phrase them. Established technical terms are not hits: "Prisoner's Dilemma", "base rate neglect". Titles and humour Jon has approved are allowlisted: "Tax Theft". Idioms are not SR-14 content (Jon, 4 Oct 2026 20:06): "half dead" (pot plants), "kills the claim", "neglected". Crime words are not in SR-14: neutral crime contexts are allowed, and violent crime is already tier (a). **SR-14 judges context, not keywords:** the scan is a tripwire, and a hit is a prompt to look, not an automatic fail of the content. The scan reads displayed text only; code identifiers (a CSS class named `dead`) are excluded, and so are lookup strings (`g['x']`, `'x' in g`, `hasOwnProperty('x')`). **Object keys are the exception** (Jon, 5 Oct 2026): a tier-(a) word is banned as an object key anywhere, quoted or bare, in a literal or written by assignment (`{dead: 1}`, `g.dead = …`, `g['dead'] = …`), because `Object.keys`/`entries`/`for…in` can put a key on screen. **One recorded exception: Big School Begins, William's win line, kept by Jon on 16 Oct 2026 because it names a new student's fear in order to show it untrue.** Checked by `scripts/check-content-safety.py` (CI, every game and escape room): tier (a) words fail anywhere, tier (b) words fail in humour fields (`joke:`, `theory:`, `conspiracies:` …); a new hit fails; the hits present when it was set are its `KNOWN` list, the SR-14 fix batch in todo START (now in `docs/history/todo-done.md`). A word list is a net, not a judge. First game: `correlation-or-coincidence`, rebuilt to it. | 4 Oct 2026 (amended the same evening, before merge) | Jon, 4 Oct 2026 (Correlation or Coincidence rebuild contract; rulings on PR #43) |
| SR-15 | **Every valid reason is accepted.** Where a game marks the reason for an answer, every reason that gives the answer in one step from what is drawn is accepted. A two-step item accepts the union of the reasons of every route its drawing allows; where the figure labels the intermediate angle (y), only the routes through it count (Jon: otherwise Angle Ace's L625 would accept 5 of 9 reasons and the question would stop discriminating). The game lists the accepted set (`multiReason`); the verifier derives it from the drawing and holds each two-step item's routes in a reviewed table with a one-line reason. First game: `angle-ace` (PR #79 one-step, PR #80 two-step; `scripts/verify-angle-ace.py`, `TWO_STEP`). | 6 Oct 2026 | Jon, 6 Oct 2026 (Angle Ace contract, audit F13; ruling on L638 and L625) |
| SR-16 | **A true statement is never a wrong option.** An option with the right value by a wrong method names the fault in its own text, or goes. A distractor may carry a stored reason, shown as feedback (e.g. "missing + c"). | 6 Oct 2026 | Jon, 6 Oct 2026 (20:30), rulings on audit tranches 3-6 |
| SR-17 | **Conventions and precision are stated in the question:** quartile method; wheel type; Monty Hall's host knowing; "simplify" names the form (Boolean, algebraic, trig); mechanics items state g; approximations state the number of terms and the precision; "speed" keys the magnitude; complex items state r > 0 and the argument range; a scalar multiple of an eigenvector is never a wrong option; rounded natural frequencies say so or use whole-count populations; multiple-choice answers state their precision (SR-1 applies to MC); square roots in rearranging state "positive". Notation puzzles (6÷2(1+2)) are removed. | 6 Oct 2026 | Jon, 6 Oct 2026 (20:30), rulings on audit tranches 3-6 |
| SR-18 | **Game-specific rulings.** Probability Paradox states assumptions; Sleeping Beauty accepts 1/2 and 1/3; the envelope item is "can't tell". Word Problem Decoder: one category scheme, both accepted where both fit. Spot the Error: a strategy choice is not an error. Truth Buster's statements are worded so the key holds as written. | 6 Oct 2026 | Jon, 6 Oct 2026 (20:30), rulings on audit tranches 3-6 |
| SR-19 | **Bank size alone never unlists a game.** | 6 Oct 2026 | Jon, 6 Oct 2026 (20:30), rulings on audit tranches 3-6 |
| SR-20 | **When a game is unlisted.** A game is unlisted until its verifier merges when a level reaches CRITICAL (10%+ of its items mark a correct answer wrong or a wrong one right) or 3+ items mark a correct answer wrong. Jon may unlist beyond this (tranche 5: all eleven). An existing game unlisted for faults keeps its page live and indexed (no noindex, so existing and Google Classroom links and search results still work) and carries the correction notice (`<!-- maffs-correction-notice -->`, `scripts/audit-register.py`), which goes when it is relisted. Exception: SR-32. Exception (Jon, 2 Dec 2026; contract GRAPH-SKETCHER-NOINDEX): a game Jon unlists because he judges it not good enough, rather than for audit faults, carries a robots noindex until it is relisted, so a search never makes it a visitor's first impression of the site; the pages that carry noindex are check-meta.py's NOINDEX list, and relisting removes the entry and the tag. | 6 Oct 2026 | Jon, 6 Oct 2026 (20:30), rulings on audit tranches 3-6 |
| SR-21 | **Relisting an unlisted game.** A game unlisted for audit faults is ready to relist when its verifier runs in CI and the findings register has no open CRITICAL or HIGH entry for it. The home lane relists every ready game in one batched docs PR. That PR puts back everything the unlisting removed: the roster row in its old section, the portal cards and weekly-fact links, the sitemap, the spec map, the leaderboard hub row (out of `NOT_ON_HUB`), and `/resit/` and parent-guide links. Open MEDIUM and LOW entries do not hold a game back; they stay in the register. A game still on the cloud lane's `cloud-remaining` list (`scripts/answer-lock-state.json`) waits until it comes off it, and Jon may hold a named game (expectation-station, 7 Oct). | 7 Oct 2026; the list's file, 19 Oct 2026 | Jon, 7 Oct 2026, contract F1; Jon, 19 Oct 2026, contract ANSWER-LOCK-STATE |
| SR-22 | **One leaderboard per mode or session length.** Where a game's modes or session lengths have different maxima or measure different things, each has its own board (its own level key in the leaderboard name); runs never share a board with a mode they cannot be compared to. Prime Sprint's board key (its session length) is shown on the hub, so a student sees which board a score is on. Prisoner's Dilemma ranks the tournament total only: single matches against one opponent are not submitted. New level keys are added; existing keys never change (SR-11). Open entries it decides: proof-builder-t5-023 and prisoners-dilemma-t4-001 (code still to change). | 7 Oct 2026 | Jon, 7 Oct 2026, his ruling R15 |
| SR-23 | **Timers follow `docs/rules/timer-policy.md`.** A game listed under Hidden Count-Up runs a silent clock with no score multiplier, its time shown on the results screen only. Trig Identity Duel and Glorious Gantt Game follow it, as listed (their timers are visible now and Trig Identity Duel's feeds the score); scores before the change will not compare with scores after it, and that is accepted. Open entries it decides: trig-identity-duel-t2-010 and the timer part of glorious-gantt's entry at :783/:968 (code still to change). | 7 Oct 2026 | Jon, 7 Oct 2026, timer ruling |
| SR-24 | **A counterexample must refute the statement as written, not a softer one.** For Spot the Error-type games; read with SR-16 and SR-18. | 8 Oct 2026 | Jon, 8 Oct 2026 (contract CTX's "For Jon" list; first written in a CLAUDE.md handover, 5 Oct 2026, SR-14 fix batch) |
| SR-25 | **Words, figure and key must agree.** A question's text, its drawn figure and its key describe the same thing (Circle Theorem Spotter Q19: the figure drew the point on the minor arc while the text said major; a centreCirc `inside` flag puts C inside the marked angle). SR-8 covers what follows a changed key; this covers text against figure. | 8 Oct 2026 | Jon, 8 Oct 2026 (contract CTX's "For Jon" list; first written in a CLAUDE.md handover, 3 Oct 2026, PR #11) |
| SR-26 | **Growing banks.** "A bank that is too small, or holds duplicates, is fixed by growing it, never by swapping single items. Growth is generated from parameters, so duplicates cannot occur and every distractor comes from a nameable student error. New real-world contexts still stop for Jon. A game's bank is grown only after its verifier runs in CI, so every new item is checked as it arrives." | 12 Oct 2026 | Jon, 12 Oct 2026 (chat, VERIFIERS-20) |
| SR-27 | **Superseded by HOME-LEAN (15 Nov 2026; §12): neither lane runs check-changed.py before pushing, so this substitute list no longer applies. Kept as history.** **Pre-push checks for verifier-only PRs.** "A PR whose only changes are a new or edited scripts/verify-<slug>.py, that game's findings file and the lane's handover runs, instead of check-changed.py: the verifier and its self-test; ci-groups.py --check; audit-register.py --check; check-verifier-coverage.py; check-context-size.py. CI runs the rest. A PR that also changes a game page, a shared asset or any other script runs check-changed.py as before." Why: the full run took about 30 minutes in the cloud container and reported only environment failures (missing esprima and WebKit, blocked KaTeX CDN), while CI minutes are free. | 12 Oct 2026 | Jon, 12 Oct 2026 (chat, VERIFIERS-20) |
| SR-28 | **Algebraic terms divide as a whole.** A term such as 2x² is one object: implied multiplication binds tighter than ÷, so 6x⁷ ÷ 2x² means division by 2x². Such stems are not ambiguous and need no brackets; SR-17 does not apply. A stem is ambiguous only if it reads two ways under this convention (for example ÷ followed by a sum or a bracket). | 12 Oct 2026 | Jon, 12 Oct 2026 (chat, ruling on index-laws-v20-001) |
| SR-29 | **A listing names who a game is for, not a version of it.** A card or roster row may list an audience that a game's single bank suits, beside the level it was written for, provided the game offers that audience no separate level, level selector or board. The listing names who the game is for, not a version of it. A game that offers a level must serve content for it. This narrows "A level that serves another level's items is not listed as that level" (recorded with SR-16 to SR-20, below): read the two together. `scripts/check-levels.py` holds the permitted listings in `AUDIENCE_LISTINGS` and fails if one gains a level selector or a separate board. | 13 Oct 2026 | Jon, 13 Oct 2026 (level listings) |
| SR-30 | **New builds ship checked.** A new game, room, mode or stage has its verifier running in CI in its first PR; it enters every shared check's MIGRATED list directly (theme, answer lock, levels); it has a findings file (rooms: docs/audits/findings/<slug>.yml, accepted by audit-register.py since AUDIT-ROOMS). A live wrong answer on an existing game outranks any build. One new build in flight at a time alongside improvement work. (Replaces the build freeze, lifted the same day.) | 15 Oct 2026 | Jon, 15 Oct 2026; §0.2 |
| SR-31 | **Standing rules for STOP IFs** (Jon, 27 Oct), for every contract from now on unless it says otherwise. A STOP IF means "don't do the risky thing": it doesn't mean sit idle. Apply these defaults, record each in your report under "Decided for you", and keep working: • Too few questions for a stage or type: widen the ranges within the same tier and topic until it meets the minimum, and list what you widened. Stop only if it's still short. • It won't fit the phone or laptop rule: park that item with screenshots and measurements, put it on the known-failures list with its reason, and carry on with the rest of the contract. • It needs a shared file another lane holds: write the change on its own branch, don't merge it, report it, and carry on with everything else. • Main is red because of another lane: keep working and keep PRs ready. Only the merge waits. Never override it yourself. • The count goes past a STOP IF threshold (e.g. "more than 3 games"): finish the rest, then report the list and the counts together, not one at a time. • Wording, layout, names, test structure: decide, and list it for Jon. • Still a real stop: a mathematically wrong answer you can't resolve; anything collecting new data; deleting or overriding anything; a design question with no reasonable default. For those, park the item, write the exact question in the handover, and move to the next queued item. If the queue is empty, say so and stop. | 27 Oct 2026 | Jon, 27 Oct 2026; recorded by the cloud lane, `docs/history/contracts/2026-10-27-standing-stop-rules.md` |
| SR-32 | **Same-day fix of a CRITICAL level.** A CRITICAL level whose fix a standing ruling already decides is fixed the same day in its own PR, without unlisting, and reported to Jon after; stop and ask only for a new stem, context or convention, or if it cannot merge the same day. An exception to SR-20. | 13 Oct 2026 | Jon, 13 Oct 2026 (SWEEP-1); confirmed 9 Nov 2026 |
| SR-33 | **Foundational skills are priority-audience work.** Primary-level skills (place value, number bonds, times tables, crossing the tens, the four operations, first fractions) count as §0.2 priority 3 when built for teenagers and adults: resit students' gaps often go back to primary school, which is why Functional Skills Entry Levels exist. A game made only for young children (a child-only look and wording) stays priority 7. Where a game also serves a primary class, build one bank with two looks, as Sums in Disguise does: the adult version on the main site under SR-11's age-neutral labels, the child version a separate unlisted page. | 18 Nov 2026 | Jon, 18 Nov 2026 (chat) |
| SR-35 | **On a phone, playability beats personality.** Decoration (pictures, characters, art, animation) shrinks or steps aside before it costs the fold or adds a scroll; it grows only where the screen has room. "No point being pretty or cute if it's unplayable because of scroll issues." | 26 Nov 2026 | Jon, 26 Nov 2026 (chat) |
| SR-36 | **Feedback teaches.** Every marked answer shows why. After a wrong answer: the mistake named, where the game knows it, then the working. After a right answer: a short reason, one or two lines, never just "Correct" or a restated answer. This matters most in multiple choice, where a right answer may have been a guess. A game whose right-answer feedback gives no reason does not meet the rule. Rulings (Jon, 4 Dec 2026): (1) an escape room meets SR-36 through its named misconceptions and its hint ladder, not lock by lock; (2) SR-36 does not apply where a round has no right answer (Prisoner's Dilemma); (3) a reason one tap away does not meet it: every marked answer shows at least one line of reason (right) or working (wrong) without a tap, and a Why/Working card may hold the fuller version. Detail: docs/audits/feedback-teaches-survey-2026-12-04.md. | 1 Dec 2026; rulings 4 Dec 2026 | Jon, 1 Dec 2026 (chat); rulings 4 Dec 2026 |
| SR-37 | **Gravity.** A question that uses the acceleration due to gravity states its value. A-Level questions take g = 9.8 m s⁻², as the A-Level exam papers instruct; every other level (KS3, GCSE, Core, L3, L4, Further) takes g = 9.81 m s⁻²; g = 10 is never used. | 3 Dec 2026 | Jon |
| SR-38 | **A game for the students who dread maths has its own identity.** A game whose roster levels include Year 6, KS3 or GCSE (Essentials included) must not feel interchangeable: it has at least one of **a world** (a setting or character the maths lives in), **a voice** (prompts and feedback written for this game, not generic "Correct!") or **a mechanic or look of its own** (how you answer or what you see belongs to this game). The test is whether a student would know which game they're in from a screenshot of a question. Humour is welcome where it fits, but it is never the test, and students working through questions may not notice it. A game serving only A-Level, A-Level Year 2, Further, Core, L3 or L4 is judged on correctness and scaffolding; personality there is optional, and a game without it is finished. Rigour is never traded for personality at any level. *(Jon, 10 Dec 2026, revised 12 Dec 2026: "Not every game has to be funny, but every game must have something different so it doesn't just look like AI slop but with correct maths.")* | 10 Dec 2026; revised 12 Dec 2026 | Jon, 10 Dec 2026 (chat); revised by Jon, 12 Dec 2026 (chat) |

**Also recorded with SR-16 to SR-20** (Jon, 6 Oct 2026, 20:30):
- Start screens and cards state what the code does (timers, scoring claims).
- A level that serves another level's items is not listed as that level. Narrowed by SR-29: an audience that the game's single bank suits may be listed, if the game offers it no separate level, selector or board.
- Verifiers recompute explanation and hint figures, not just keys.

**Still stops for Jon**, whatever the rulings say:
- New content choices: contexts, numbers, a question's level.
- Spec mappings (todo §1.42).
- Anything in Jon's voice: `/updates/` entries, the bio.
- Privacy, data collection or public claims (§1, §3.3).
- Design or theme changes (§7.5).
- Anything irreversible.

**Adding a ruling.** When Jon rules on something that generalises, it becomes the next SR number,
dated, with its source, in the same PR as the work that prompted it. A ruling is changed only by Jon,
and the change is dated in its row.


## 0.4 Findings register

Every audit finding lives in `docs/audits/findings/<slug>.yml`, one file per game (so parallel fix PRs never edit the
same file), in the audits' own schema (`scripts/audit-register.py` holds it). `docs/audits/REGISTER.md` is generated
from them: counts by severity, status, class and game; open CRITICAL and HIGH by game, Year 6/KS3/GCSE/Core first; the
audit-progress dashboard (the former exit bar, no longer a gate: §0.2); and the live games no audit has covered. CI (the site-wide checks) fails if a
file breaks the schema, a `fixed` entry names no PR, or a roster-Unlisted game has no file.

**No PR edits REGISTER.md** (7 Oct 2026). Every fix PR used to regenerate it, so any two PRs open at once conflicted
on it. The workflow's `register` job regenerates it on every push to main, after the Gate, and commits it as the
workflow (`Regenerate REGISTER.md [skip ci]`) if it changed; on a PR, `audit-register.py --check` validates the
per-game files only and never reads REGISTER.md. So the file on main can lag a merge by a minute, never more.

**A fix PR closes its entries in the same PR, in its own game's file only:** set `status: fixed` and `pr: <n>` on
each entry it fixes in `docs/audits/findings/<slug>.yml`, and edit no other register file. An entry closed by a ruling, not a code
change, is `status: ruled` with `ruling:` naming the SR. A new audit adds its findings to the game's file (a second
`audited` entry when the game was audited before); ids are `<slug>-t<n>-NNN` (tranche n) or `<slug>-r-NNN` (resit audit).
Audit-progress points 3 and 6 are stated in the script (`SHARED_CHECKS_GREEN`, `SWEEP_DONE`): the PR that meets one sets it.

**The per-game files are edited by hand** (Jon, 8 Oct 2026; since 7 Oct, when the one-off builders were retired to
`~/.maffsgames-local/register-build/`), one game's file per PR; REGISTER.md never (above).

---

# 1. Analytics — Dual Logging (GA4 + Google Sheets)

Every game sends events to both GA4 and a Google Sheets backend via the `mfg()` wrapper function in `schools/assets/analytics.js`.

## 1.1 GA4 Configuration

GA4's tag is loaded only by `schools/assets/analytics.js`, and only on the live host, `maffsgames.co.uk` and `www.maffsgames.co.uk` (Jon, 12 Oct 2026, contract GA4-LIVE-ONLY). Until then every page carried its own copy of the gtag snippet with no hostname check, so test runs, local servers and previews sent page views to GA4: the property showed 112 active users at 800×600 (headless Chrome's default screen) with 2 s average engagement and no key events, against 976 in total (12 Sep to 11 Oct 2026). A page therefore carries **no snippet**; it loads `analytics.js` exactly once, at its own relative path, and the file defines `dataLayer` and `gtag` before anything calls `mfg()` and configures the tag exactly as the snippet did (`send_page_view: true`, `storage: 'none'`, `anonymize_ip: true`). `scripts/check-analytics-loader.py` (CI) fails a page that carries the tag, a page that loads `analytics.js` other than once, and an `analytics.js` whose loader is outside the hostname gate; `scripts/test-analytics-loader.py` proves it in Chromium. Cookieless mode: no cookies dropped, GDPR/PECR compliant.

```html
<script src="../../schools/assets/analytics.js"></script>
```

Crawlers still reach GA4 from the live host; filtering them is a separate decision. **Data collected before 12 Oct 2026 still includes test traffic: exclude 800×600 in any report on dates up to the merge.**

| **Property** | **Value** |
| --- | --- |
| Measurement ID | G-992JLHLP2D |
| Stream URL | https://maffsgames.co.uk |
| Stream ID | 13898555479 |
| Mode | Cookieless (storage: 'none'). No personal data collected. |

## 1.2 Google Sheets Backend

| **Property** | **Value** |
| --- | --- |
| Spreadsheet name | MaffsGames Events |
| Location | Jon's Google Drive (Jon, owner) |
| Apps Script code | docs/apps-script-endpoint.js |
| Dashboard tab | Auto-rebuilds daily: 4 charts and the tables in §1.4 |
| Daily email report | 7am UK time to Jon (owner) |
| Row limit protection | Auto-deletes oldest 10% at 9M rows |

### 1.2.1 GA4 country tabs (8 Oct 2026, Jon's ruling)

Three tabs in the **MaffsGames Events** spreadsheet hold GA4's daily figures (two by country, one by traffic source; DASHBOARD-GLANCE, Jon, 18 Nov 2026), read from the Google Analytics Data API (advanced service `AnalyticsData`, property `properties/528531831`, the property of stream 13898555479). They are aggregates GA4 already holds. Nothing new is collected, and the site, `analytics.js`, the events endpoint and the privacy page are unchanged. **Live only once Jon has installed it** (`docs/ga4-country-setup.md`).

| Tab | Columns |
| --- | --- |
| GA4 country daily | date, country, activeUsers, sessions, engagedSessions, eventCount |
| GA4 country events | date, country, eventName, activeUsers, eventCount, for page_view, game_started, question_answered, game_completed |
| GA4 sources daily | date, sessionSource, sessionMedium, deviceCategory, landingPage, sessions, engagedSessions, activeUsers (from 18 Nov 2026; never city, region or any location finer than country) |

- **Code:** `docs/apps-script-ga4-country.js`, a script file in the Sheet's bound Apps Script project beside the endpoint's `Code.gs`. Its names are prefixed `GA4C_`/`ga4c`/`ga4Country` so the two cannot clash. It is not part of the web app deployment. Setup is in `docs/ga4-country-setup.md`; the test is `scripts/test-ga4-country.py` (CI, B3).
- **Schedule:** `ga4CountryDaily`, between 06:00 and 07:00 UK time, before the 07:00 report.
- **The 48-hour settle window:** GA4 revises a day's figures for about 48 hours. So each run fetches the last **three** complete days and **replaces** those dates' rows. Re-runs never duplicate, and no other date changes. `ga4CountryBackfill` replaces 1 Sep 2026 to yesterday and is safe to re-run.
- **The events tab is never read or written.** Sheets are reached only by the three tab names, and new tabs are added at the end.
- **Read by the Dashboard** (`docs/apps-script-endpoint.js`, read only): engaged sessions, channels, landing pages, the UK share, top countries and devices (§1.4).
- **Reading: "users" are not people here.** GA4 runs cookieless, so activeUsers and sessions count visits, not people. Real use is the game events and engagedSessions. A crawler shows page_view with no question_answered. GA4 sees less than the Sheet (blockers), so the country split is a share, not a full count.

## 1.3 Events — Required on ALL Games

Use `mfg()` not `gtag('event',...)`. The wrapper sends to both GA4 and Sheets.

| **Event** | **When** | **Parameters** |
| --- | --- | --- |
| `game_started` | First question presented | game_slug, level, mode (if applicable); aa (from 22 Nov 2026, AA-USAGE #880): true or false where the page has an Aa toggle, absent where it has none |
| `mode_selected` | Mode chosen (multi-mode games only) | game_slug, mode |
| `question_answered` | Every answer submission | game_slug, level, question_index (1-based), correct; question_id for a game moved onto it (below, from 3 Nov 2026); first_answer: true on the first answer of each run (from 4 Dec 2026, FIRST-ANSWER), absent on every other |
| `game_completed` | Results screen reached | game_slug, level, score, questions_answered, questions_correct |
| `personal_best_set` | New PB recorded in localStorage | game_slug, level, score, previous_best |
| `game_abandoned` | The page is left (pagehide) after `game_started` with no `game_completed`; once per game (automatic via analytics.js). **Since 11 Oct 2026; before then it fired whenever the page was hidden** | game_slug, level, question_index, elapsed_s (whole seconds since this visit's real `game_started`, stamped by `mfg()`; since 21 Nov 2026, QUIT-TIME) |

**Rules:**
- `game_slug` hardcoded to match directory name
- `level` from game state / URL param
- `question_index` is 1-based — use existing counter variable
- Games without levels use level `'all'`
- Multi-mode games MUST include `mode` on all events
- Abandon tracking handled automatically by `analytics.js` on `pagehide` (Jon, 11 Oct 2026, contract
  ESCAPE-ANALYTICS). `mfg()` drops any `game_abandoned` sent while the page is not being left, so a game's
  own visibilitychange call is a no-op. **Abandon figures change meaning on 11 Oct 2026:** before it, every
  tab or app switch mid-game logged an abandon (and a game finished afterwards counted as both abandoned
  and completed); from it, only leaving the page does. **The trade-off:** a phone tab put in the background
  and later killed by the OS fires no pagehide, so it sends nothing; abandons on mobile are undercounted.
- `elapsed_s` on `game_abandoned` (Jon, 21 Nov 2026, contract QUIT-TIME) is set in `mfg()` and nowhere else: the
  clock starts at a real `game_started` (after "Browsing is not starting", so a level switch or re-click with
  nothing answered does not reset it; an escape room's resumed visit counts from its own start). No start known:
  left unset, never 0. No other event carries it, and no session id or other identifier is sent.
- An escape room sends `question_answered` for lock attempts only, numbered 1 to 3; searching the room
  sends nothing (until 11 Oct 2026 each first search was a correct answer at question_index 0)
- **An escape room's times (Jon, 7 Nov 2026, contract ROOM-TIMES).** `game_completed`'s `detail` is exactly
  `<escaped|timeout> wrongs:<n> hints:<n> used:<s> played:<s> locks:<t1>,<t2>,...`, e.g.
  `escaped wrongs:1 hints:2 used:612 played:567 locks:182,431,567`. **used** is the room's clock, the end card's
  "Time taken": real seconds plus each wrong setting's penalty (hints are free), capped at the room's total, so a
  timeout always reads the total. **played** is the seconds the clock actually ran. So used − played = wrongs × the
  room's penalty, except when the last wrong setting runs the clock out, where it is less (used stops at the total).
  **locks** are the played-second at which each lock opened, in the room's lock order (room.js), `-` for a lock not
  opened. Every other parameter is unchanged. A game resumed from a save made before 7 Nov 2026 reports played and lock
  times from the resume only (its locks opened earlier read `-`; used is still right). One engine sends it for every
  room (`escape-rooms/assets/engine.js`); the longest a live room can send is under GA4's 100 characters, held by
  `scripts/test-escape-times.py` (CI). **The Sheet:** column S, `detail`, after `question_id`, from endpoint version
  `2026-11-07-a` (`docs/apps-script-endpoint.js`); blank in every row written before Jon's redeploy. The engine is its
  only sender: lock id on `question_answered`, `lock:step` on `hint_used`, `fresh`/`resumed` on `game_started`, all
  dropped by the Sheet until then. In GA4 `detail` is reported only once registered as a custom dimension (§8.3).
- Do not add additional data collection without explicit approval from Jon

**Which question: `question_id` (Jon, 3 Nov 2026, contract QUESTION-ID; Jon approved the field that day).**
`question_index` is the position in a shuffled round, not the question, so no game's hard questions could be found from
the data. A game now names the question with one of two fields on `question_answered`, read by `analytics.js`:
`question_id`, the game's own stable id, sent as it is (cut to 40 characters); or `question_text`, the prompt as shown,
from the game's own bank, which `analytics.js` turns into `question_id` = `h` + the 8-hex-digit FNV-1a hash of the
normalised text (NFC, each run of whitespace to one space, trimmed, UTF-8). **The text itself is never sent, and nothing a
student types is ever passed as `question_text`.** With neither field the event is unchanged.
- **The Sheet:** column R, `question_id`, after `seq` (`docs/apps-script-endpoint.js`, version `2026-11-03-a`). Live once Jon
  redeploys the endpoint (`docs/apps-script-redeploy.md`; the first post writes the header); rows before that have it blank.
- **GA4:** sent as an event parameter on `question_answered`. **Jon registers it as an event-scoped custom dimension**
  (Admin, Custom definitions, parameter `question_id`); until then GA4 receives it but does not report it, and GA4 reports
  only from the day it is registered.
- **Reading it:** `python -X utf8 scripts/decode-question-ids.py <slug>` prints each id beside its question, for a game
  whose bank is static (Sequence Solver first).
- **Moving games onto it, warn first (§7.8.4):** `scripts/check-question-id.py` (CI) fails a site whose `question_answered`
  names no question unless it is in the check's EXEMPT dict (a site with no question to name, each with its reason: Trig Wars and Prisoner's Dilemma; the warn list is gone, 31 Dec 2026), fails a
  `question_text` that reads a typed `.value`, holds each decodable game's page to its recipe and its ids to no collision,
  and proves in Chromium that the text reaches neither GA4 nor the Sheet. Reason: §12, QUESTION-ID.

### Portal events (root `index.html` only — not games)

| **Event** | **When** | **Parameters** |
| --- | --- | --- |
| `filter_applied` | A level pill, topic pill or the New & updated toggle is clicked; or 1000 ms after the last search keystroke, and only if the trimmed query changed | level, topic, fresh, search_used, search_length, search_query, result_count, trigger |
| `game_card_clicked` | A `.game-card` link is clicked, via one delegated listener | the same seven state parameters, plus game_slug and section |
| `section_clicked` | A labelled element in a portal feature section is clicked (a link), or a labelled toggle is opened. Any page that loads `analytics.js`, via one delegated listener there. action: `open-link` (a link), `download` (a link with a download attribute, or any other element with data-mfg-download, e.g. a button whose handler builds the file in the browser; every one is labelled, scripts/check-download-labels.py, DOWNLOAD-COUNTS 20 Nov 2026 and UGH-STATS-BUTTON-DOWNLOADS 21 Nov 2026), `toggle-open` (a toggle opened) | section, item, position, action, plus game_slug, filter_type, filter_value |
| `ticker_clicked` | A score in the score ticker is clicked (every score the ticker shows has a portal card and links to it; contract TICKER-LINKS, Jon, 7 Nov 2026; TICKER-LISTED, Jon, 27 Nov 2026), via one delegated listener on the ticker | game_slug (the score's game), detail: `high` \| `weekly` \| `plain` (its badge; the Sheet's `detail` column) |

`trigger` is `level` \| `topic` \| `fresh` \| `search` \| `reset`. (`reset` is sent when a typed
portal search is emptied; Jon, 29 Sep 2026.) `section` is the containing section's id, or its heading text
when it has none, which is currently always the case: `KS3`, `GCSE`, `New for 2026/27` and so on.
`search_query` is trimmed, lowercased and truncated to 40 characters. `result_count` is
**re-read from `#gameCount`**, which is where `applyFilters()` writes its de-duplicated total — a
game appears in several sections and must not be counted twice.

**Why these two events carry `filter_type` and `filter_value` as well.** The Apps Script endpoint
writes a fixed column list and silently drops any key it does not already name, so every parameter
above reaches GA4 but only `event`, `game_slug` and `level` would reach the sheet. `filter_type` and
`filter_value` are reserved columns nothing else writes, so the whole state is packed into
`filter_value` in this exact key order:

```
v1|level=<level>;topic=<topic>;fresh=0|1;su=0|1;sl=<search_length>;q=<search_query>;n=<result_count>
```

`filter_type` carries the `trigger` on `filter_applied` and the `section` on `game_card_clicked`.
The `v1|` prefix allows the format to change later without breaking rows already written. `;`, `=`
and `|` are stripped from `q` before encoding so a search term cannot break the parsing.

Two architectural rules, because the cards are due to be generated from a single metadata source:
`getFilterState()` is the only reader of filter state, and card clicks use **one** delegated
listener rather than handlers on the ~130 duplicated `.game-card` elements.

Nothing fires on page load: `filter('all')` runs during setup, and `mfgPortalReady` is only set
true afterwards.

**Feature sections are tracked by label, never by code (1 Oct 2026).** Before this, only the
Misunderstood Maths card (its own `fact_*` handlers) and game cards were tracked; the escape-rooms
band, the parent guides strip and every show/hide toggle recorded nothing, because each section's
tracking had to be written by hand. Now one capture-phase listener in `schools/assets/analytics.js`
handles any element carrying `data-mfg-item` inside an element carrying `data-mfg-section`:

```html
<div data-mfg-section="escape-rooms">
  <a data-mfg-item="hamster-heist" href="escape-rooms/hamster-heist/">…</a>
  <button data-mfg-item="show-all" aria-expanded="false">Show all rooms</button>
</div>
```

**Adding the two attributes is the only step to track a new section.** A link fires
`action: "open-link"`; an element with `aria-expanded` fires `action: "toggle-open"` only when it is
opening (read in the capture phase, before the page flips it), as `fact_expanded` does. `position` is
1-based among the section's labelled items in page order. The listener never calls
`preventDefault` or delays a link; `mfg()` posts with `keepalive`. Never label anything inside a
`.game-card`: one click would then fire both events. Sheet columns (the endpoint keeps a fixed list):
`item` → `game_slug`, `section` → `filter_type`, and `v1|pos=<position>;action=<action>` →
`filter_value`. Labels on the portal: `escape-rooms` (13 items), `parent-guides` (1), `new-and-updated`
(its "Show them" toggle), `essentials-link` (the homepage badge, item `open-essentials`).
`scripts/test-section-clicks.py` (CI) clicks every labelled element and checks the payload, and that game
cards and `fact_expanded` are unchanged.

**Renamed values, 8 Oct 2026 (contract ESSENTIALS: /resit/ became /essentials/).** The event (`section_clicked`)
and its parameters are unchanged; only these values changed, so the Sheet and GA4 read across the date by
mapping old to new: section `resit-link` -> `essentials-link` (homepage badge), item `open-resit` ->
`open-essentials`, section `resit` -> `essentials` (the page itself; its items, the game slugs, `contact`
and `spec-map`, are unchanged). Page views: `/resit/` before 8 Oct 2026 is `/essentials/` after; `/resit/`
after that date is the redirect stub (a hop, not a visit).

## 1.4 Dashboard Charts (auto-updating)

1. **Top Games** — bar chart, 7-day, sorted by starts
2. **Level Split** — pie chart, KS3/GCSE/A-Level/Core/L4/Further
3. **Accuracy by Game** — bar chart, question games only, at least 30 marked answers, sorted lowest first; overall accuracy from question games only
4. **Hardest Questions** — table, question games only, by game + level + `question_id` (decode with `scripts/decode-question-ids.py`), at least 10 attempts; rows without a `question_id` left out, and the heading counts the games that send one
5. **Escape Rooms** — table, per room: started, escaped (a `game_completed` whose `questions_correct` equals its `questions_answered`, above 0: contract ROOM-ESCAPED, from endpoint `2026-11-04-a`; any other completion is timed out, its own column), escape rate, attempts per lock opened (marked answers ÷ correct answers), lowest escape rate first
6. **Daily Activity** — line chart, 30-day trend: games started (left axis) and questions answered (right axis), series named from the header row, straight lines

**At a glance (contract DASHBOARD-GLANCE, Jon, 18 Nov 2026).** Before the tables above, the Dashboard answers Jon's weekly questions, in this order: **is it growing** (the last 7 days against the previous 7: games started, questions answered, % correct in points and always grey, different games played, GA4 engaged sessions); **is anything broken** (questions under 10% right on 10+ marked answers, last 30 days, on red; where students quit, by `game_abandoned`'s question_index, with fresh and resumed starts apart, the median elapsed_s and the quits within 30 s, older quits with no time left out); **are teachers using it** (probable classes: 10+ starts of one game, each within 30 minutes of the one before; starts by school day, evening and weekend; portal filters); **did my posts bring visitors** (GA4 sources by channel: Google search, other search, LinkedIn, Facebook, Tes, direct, other; top landing pages); **who uses it** (UK share, top 5 countries, devices); **is my newest game landing** (games in `schools/assets/launch-dates.json` from the last 14 days, read from GitHub); then escape rooms (item 5 above, hints by lock, time per lock from `game_completed`'s `locks:`) and Misunderstood Maths. Order after that: Top Games, Accuracy by Game, Hardest Questions, Level Split, Daily Activity last. A missing GA4 tab or launch-dates file gives one line, never a failed Dashboard.

The daily email carries the same answer sections for yesterday. **Each kind of game by its own measure** (contract DASHBOARD-METRICS, Jon, 3 Nov 2026; reason in §12): a game's kind is its optional `"answer_kind"` in `data/games.json`, `"question"` (the default) or `"shot"` (`correct` means an attempt hit, not that an answer was right: Trig Wars and Bearing Blitz); an escape room is any slug starting `escape-`. Shot games are named on one line and left out of accuracy. A `"puzzle"` (guess until solved: Equatle; contract PUZZLE-KIND, Jon, 5 Dec 2026) sends a `question_answered` per guess with `correct` true only on the solving guess, so its guesses count in every Questions answered figure but never in % correct or accuracy; it is named on one line and measured in a Puzzles section by tried, solved (of tried), not solved and average guesses per solve, from its `game_completed`, which carries `questions_answered` = guesses and `score` > 0 if and only if it was solved. The script reads games.json from `https://raw.githubusercontent.com/OrthogonalMaffs/maffsgames/main/data/games.json` once per run (Jon, Amendment 2: `data/` stays unpublished, §7.7); if that fails, every game counts as a question game and the email and Dashboard say so in one line. A blank `correct` written before 2026-09-29 20:00 UTC counts as wrong (the falsy bug stored wrong answers blank); after it a blank is not marked (Prisoner's Dilemma sends `correct: null`). Tested by `scripts/test-apps-script-report.py` (CI).

---

# 2. SEO Requirements — Mandatory on Every Page

## 2.1 Required Tags

**Every game page's, live escape room's, the escape-rooms hub's and /essentials/'s title and description are generated, never hand-written (Jon, 5 Oct 2026,
PR #72; /resit/ until 8 Oct 2026; rooms 6 Nov 2026, contract ROOM-SEARCH-TITLES).** `data/games.json` holds one search phrase and one description per roster game (plus /essentials/'s
and the hub's stated pairs); the levels come from the roster's Levels column. `scripts/apply-meta.py` writes `<title>`, the
meta description and their og:/twitter: copies; `scripts/check-meta.py` (CI) holds every page to it and is
the authority on the rules:
- Title: `<phrase> Game – <levels> Maths | MaffsGames`, at most 60 characters (over 60: GCSE only, else the
  game's lowest level; still over, `<phrase> Maths Game | MaffsGames`).
- Description: `<what the student practises> For <levels>. Free, no sign-up.`, at most 155 characters.
- "Year 6" and "Starter" never appear (SR-11): a Year 6-only game has no levels sentence.
- Room title: `<phrase> Escape Room – <level> | MaffsGames`, at most 60 characters. Room description: `Maths escape
  room on <topics>. <clock> minutes, <level>. Free, no sign-up.`, at most 155 characters: topics are the entry's required
  `topics`, written by a person, all lower case except acronyms and proper names, never read from the teacher page's lockMeta
  (whose topics carry their own commas and "and"s; Jon, 6 Nov 2026); the clock from `room.js`, never the sum of lockMeta
  minutes. The head is a room's only title: its scripts never assign `document.title`. The hub's title and description
  never count the rooms (§7.5.3); `check-meta.py` fails one that does.

To change one, edit `data/games.json`, run `apply-meta.py`, then `check-meta.py`. A new game or room gets its
games.json entry in the PR that adds it, or `check-meta.py` fails.

### Meta description
```html
<meta name="description" content="[generated from data/games.json, at most 155 characters]">
```

### Canonical link
```html
<link rel="canonical" href="https://maffsgames.co.uk/games/{slug}/">
```

### OG and Twitter tags (every game page)
```html
<meta property="og:title" content="{the generated title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="https://maffsgames.co.uk/schools/assets/og-image.png">
<meta property="og:type" content="website">
<meta property="og:url" content="https://maffsgames.co.uk/games/{slug}/">
<meta name="twitter:card" content="summary_large_image">
```

### JSON-LD structured data (portal only)
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "MaffsGames",
  "url": "https://maffsgames.co.uk",
  "description": "Free curriculum-aligned maths games for UK schools"
}
</script>
```

---

# 3. Portal Structure

`/ugh-stats/` ("Ugh, stats", 14 Nov 2026, contract UGH-STATS-PAGES) is the section that shows the site's own data and the decisions made from it: a landing page, `half-our-games/`, `whos-playing/` and `charts/`, every live figure drawn by `schools/assets/ugh-stats.js` from `answer-counts.json` and `ugh-stats.json` and held by `scripts/check-ugh-stats.py`.

## 3.1 Level Filter System

| **Filter** | **Colour** | **CSS Variable** | **Audience** | **White text on it** | **As text on `--paper` `#fff7e3`** |
| --- | --- | --- | --- | --- | --- |
| KS3 | #15803d green | --ks3: #15803d | Year 7–9, ages 11–14 | 5.02 | 4.70 |
| GCSE | #1d4ed8 blue | --gcse: #1d4ed8 | Year 10–11, ages 14–16 | 6.70 | 6.28 |
| A-Level | #c2410c orange | --alevel: #c2410c | Year 12–13, standard maths | 5.18 | 4.85 |
| Further Maths | #6d28d9 violet | --further: #6d28d9 | Year 12–13, further maths | 7.10 | 6.65 |
| Level 4 | #b91c1c red | --l4: #b91c1c | HNC/HND/BTEC Level 4 | 6.47 | 6.06 |
| Core Maths | #0369a1 sky blue | --core: #0369a1 | AQA Core Maths (1350) | 5.93 | 5.56 |
| Year 6 | #4338ca indigo | --y6: #4338ca | Year 6 tag | 7.90 | n/a |
| Reception | #be185d magenta | --rec: #be185d | Reception, ages 4–5 (MN-CORE, 17 Dec 2026) | 6.04 | 5.65 |
| Year 1 | #0f766e teal | --yr1: #0f766e | Year 1, ages 5–6 | 5.47 | 5.13 |
| Year 2 | #a16207 amber | --yr2: #a16207 | Year 2, ages 6–7 | 4.92 | 4.61 |

The values are `schools/assets/site.css`'s (the new look, NEW-LOOK-A, 10 Dec 2026), which holds the
measurements. Each is the darker shade of its old hue (green #22c55e, blue #3b82f6, orange #f97316,
purple #8b5cf6, red #ef4444, sky #0ea5e9: white text on those was 2.28 to 4.23:1, below AA); the
meaning of each colour is unchanged. Year 6 (#4338ca) replaces the Year 6 tag's inline indigo
(#6366f1 on its tint, 3.65:1).

## 3.2 Topic Filter System

Cards carry a `data-topics` attribute; the portal filters on these six tokens, and a card may carry several.

| **Token** | **Label** |
| --- | --- |
| `number` | Number |
| `algebra` | Algebra |
| `geometry` | Geometry |
| `statistics` | Statistics |
| `applied` | Applied |
| `reasoning` | Reasoning |

**Which games carry which topics is in `docs/rules/game-roster.md`, not here.** Canon used to list games
per topic and the lists went stale silently as the roster grew from 60 to 93.

**A game appears on more than one card.** Games are duplicated across level sections and the "New for
2026/27" section, so the portal holds 139 `.game-card` elements for 99 games (recounted 24 Oct 2026 from `index.html` when Football Pitches per Squared Squirrel was listed: 137 before its two). `applyFilters()` de-dupes the
visible count via `seen[href]` with `?...` stripped, so the count still reads 99. Copy cards **verbatim**
(same `href`, `data-levels`, `data-topics`) when duplicating one.

## 3.3 Privacy Page

Located at `/privacy/index.html` (canonical; `/schools/privacy/` redirects to it). Fully rewritten 20 March 2026. Discloses:
- Google Analytics (cookieless)
- Gameplay analytics backend (Google Sheets via Apps Script)
- Formspree feedback form
- Buy Me a Coffee

**Newsletter removed 2026-09-21.** It was never set up: the About page embedded a MailerLite form
whose id was still the literal placeholder `your-mailerlite-form-id`, so the signup 404'd for every
visitor who tried it, and no newsletter was ever sent. The privacy page meanwhile disclosed
MailerLite as a processor holding email addresses the site had never collected. Form, script, CSS
and disclosure are all gone, and the last-updated date moved to 21 September 2026.

There is now **no retention channel** — nothing tells a returning teacher what has changed since
they last looked. That is a real gap, and it should be reopened as a deliberate decision rather
than by quietly restoring this form: whatever replaces it needs a sender, a schedule someone will
actually keep, and a processor disclosed only once it is genuinely in use.

## 3.4 New & updated badges (Jon, 8 Oct 2026)

The "New and updated" section is built from the live badges, newest first, capped at 12 games (Jon, 3 Nov 2026).

**NEW** = a genuinely new game, first added to the portal in the window (27 Sep 2026, unchanged).

**UPDATED** (Jon's ruling, 8 Oct 2026, verbatim): The Updated badge marks a change a returning student would notice in
what they learn or how they're marked: new questions or levels, a new mode, new help or worked explanations, or
marking that changes what earns credit (for example, Linear Equation Solver's optimal-move scoring, or Gradient
Hunter's typed gradient). It is not earned by correctness fixes, the answer lock, Next-button behaviour, phone fit
or visual restyling, however visible those are.

This replaces the 27 Sep 2026 definition (in `docs/history/claude-md-archive.md`, "Previous state — 2026-09-21").
The mechanism, as built 27 Sep 2026 (copied verbatim from there; the archive keeps the history):

- Each qualifying card carries `data-badge="new"` or `data-badge="updated"` plus
  `data-badge-date="YYYY-MM-DD"` (the day the qualifying work went live), on **every** occurrence
  of that game's card — a game can repeat across several level-filtered sections, and the
  attribute has to be on all of them for the toggle to work regardless of which section is
  showing. There is no hand-placed ribbon in the HTML any more.
- One function, `applyBadges()` (top of the portal's `<script>`, run once via `applyBadges();`
  right before the first `filter('all')` — i.e. before `applyFilters()` ever runs), computes
  whether each badge is still live: `BADGE_DAYS = 56` (half a term) since `data-badge-date`. If
  live, it sets `card.dataset.fresh = '1'` (the flag `applyFilters()` already reads — that
  function itself was never touched) and renders the `.fresh-badge` / `.fresh-badge.updated`
  ribbon on that game's *first* card only. If nothing is live, it also hides `#freshBtn` entirely,
  so the toggle can never be clicked into an empty result — there is never a state where "New &
  updated" is selectable and shows nothing.
- "Today" is read through a single function, `mfgToday()`, purely so a test can temporarily
  replace its body to simulate a later date without touching the badge data — never committed.
- When a game next qualifies, add or refresh `data-badge`/`data-badge-date` on every occurrence of
  its card; nothing else to update, no list to keep in sync, nothing to remember to remove later.


## 3.5 The /updates/ page

Entries are in Jon's voice (§0.3, "Still stops for Jon").

- **An unlisted game gets no line** (Jon, 20 Dec 2026; §12 UPDATES-UNLISTED): its "New" line goes in with the PR that lists it.

- **Writing an entry about a false claim:** describe it, don't quote it (Jon, 8 Oct 2026: quoting a wrong figure
  repeats it). `check-public-claims.py` blocks the literal "No data collected" on /updates/ like any other live page.
  (First written 3 Oct 2026 in a CLAUDE.md handover; contract CTX.)

---

# 4. Complete Game Roster

**The roster lives in `docs/rules/game-roster.md`** — 96 numbered rows (plus a Withdrawn section), with slug, levels, topics and a
one-line description each. It is maintained; this document is not the place for a second copy.

Canon held its own 60-row table until 8 September 2026. By then it was **33 games behind**, still
listed four curriculum gaps that had already been filled, and nobody had noticed because both
tables looked plausible on their own. That is the reason for the split at the top of this file.

## 4.1 Shape of the roster

| **Section** | **Games** |
| --- | --- |
| KS3 | 34 |
| GCSE | 27 |
| Core Maths | 10 |
| A-Level | 17 |
| Further Maths | 5 |
| **Total** | **93** |

Section is the game's home level, not its only one — most games declare several tiers in `data-levels`.

## 4.2 Games not on the portal

| **Slug** | **Why** |
| --- | --- |
| `the-perfect-prank` | The original escape-room prototype, built to the old 40-minute spec. Unlisted on purpose and kept as the long-form example. It has a directory under `games/` but no portal card, which is why `games/` counts 95 and the site says 93 |

`just-pythag-it-bruv` was here from 4 Oct 2026 (merged unlisted, `noindex`, for Jon to play first). Jon approved it after
playing it (recorded 8 Oct 2026, contract RELIST-3); it is now listed: portal, `/essentials/` (Geometry and measures), spec
map G20, sitemap and the leaderboard hub.

## 4.3 Games excluded from leaderboards

`constructions-lab` and `given-that` — non-scored, exploratory formats. They are the only two of the
99 that do not call `submitScore()`. (`distinctly-average` was briefly a third, 29 Sep 2026; Jon ruled it
should have a leaderboard, so it is wired and **held** rather than excluded — see §9.)

## 4.4 The calculator tag

**Every game carries a Calculator field (Jon's contract, 4 Oct 2026),** the last column of
`docs/rules/game-roster.md`. It matters for paper-specific revision: every GCSE maths
exam has a non-calculator paper and calculator papers.

| **Value** | **Means** | **Start screen** |
| --- | --- | --- |
| `required` | The questions need a calculator (Pythagoras to 1 d.p.) | "Calculator required" |
| `scientific` | The questions need a scientific calculator (powers beyond ², ln/log, eˣ, trig, π); the on-screen calculator shows its scientific keys (contract SCI-CALC, 9 Oct 2026) | "Scientific calculator required" |
| `not allowed` | Practice for a non-calculator paper; the numbers are chosen to be done by hand | "Non-calculator" (Jon, 6 Oct 2026) |
| `optional` | Either works; the shared calculator is there behind its "Calculator" toggle, closed, for a student without one (CALC-OPTIONAL, Jon, 28 Oct 2026) | "Calculator optional" |
| `untagged` | Not yet decided. Every game starts here and is tagged in its own PR | nothing |
| `by stage` | A staged game whose stages differ (contract CALC-BY-STAGE, Jon, 23 Oct 2026): each stage has one of the four values above it, `untagged` excepted | each stage's badge on its choice; the header shows the badge of the stage being played |

**`by stage`: the map, the badges, the check (CALC-BY-STAGE, 23 Oct 2026).** A game tagged `by stage` declares
its stages once in its page, keyed by its stage (mode) keys: `<script type="application/json" id="maffs-calc-stages">{"stage-1": "not allowed", …, "stage-4": "scientific"}</script>`,
each value `required`, `scientific`, `not allowed` or `optional`. Each stage's choice on the start screen carries that stage's badge,
the usual markup and wording with `data-stage="<key>"` added (an `optional` stage shows "Calculator optional"), and
the header shows the badge of the stage being played, filled in at run time. `scripts/check-calculator.py` enforces, statically: the
map is there and valid, and only on a `by stage` game; one badge per badged stage, of its value; no other full badge on the page;
calculator.js and keypad.js when any stage is `required`, `scientific` or `optional`, a `keys: 'scientific'` mount when any stage is `scientific`,
and no calculator.js when no stage needs one. That the calculator mounts in its stages only, and the header follows the stage, is
checked by the game's own verifier in play. Whole-game values are checked exactly as before. First planned user: `take-a-walk` (in its own PR).

**`optional` loads the calculator (CALC-OPTIONAL, Jon, 28 Oct 2026).** A game or stage tagged `optional` loads calculator.js and keypad.js
like `required`, shows `<span class="calc-badge" data-calc="optional">Calculator optional</span>` (start screen, and the header of the
stage being played), and mounts the shared calculator behind its "Calculator" toggle, closed; the student's own calculator is still
welcome. The tag is per game or per stage, never per question: there is no per-question calculator field. A bank's `friendly` boolean
only decides whether the "Try it with pen and paper" hint (Jon, 28 Oct 2026; it was "Try without a calculator", which implied mental
maths) shows on that question, and is true where every step is a standard Foundation non-calculator method with a few lines of working:
percentages built from 10%, 5% and 1% of round amounts that make whole pence, a sector read as a fraction of 360 that simplifies by
common factors of 12 or under, increases and decreases built the same way. Not friendly: long multiplication or division of awkward
numbers (12% of £379) or a decimal that does not end. Each bank writes its rule in its header and its wording once, as `HINT`; the games
read it from the bank. The game's own verifier checks
in play that the toggle is there on every question of an `optional` stage and the hint only on friendly ones. A game that offers no
calculator at all (for example a chart-reading or probability game with no arithmetic worth a calculator) is `not allowed`.

**One badge, one style.** The start screen shows `<span class="calc-badge" data-calc="…">…</span>`,
styled once in `schools/assets/theme.css` (`.calc-badge`; `data-calc="required"` takes `--hint`,
`"not-allowed"` takes `--wrong`, anything else `--muted`, all AA on `--surface-alt`). A game never styles
its own. A `required` game also says **"Use a calculator."** on every question (Jon, 4 Oct 2026). First
users: `just-pythag-it-bruv` (`required`) and `estimation-engine` (`not allowed`, PR #74); every other game
is `untagged` and its display is unchanged.
When `games.json` is built (§3.12) the field moves there with the rest of the roster.

**The on-screen calculator, `MaffsCalc` (4 Oct 2026).** Many resit students do not own a scientific
calculator, so every `required` game carries one: `schools/assets/calculator.js` (global `MaffsCalc`),
styled in `theme.css` (`.maffs-calc*`, tokens only; a game's `--accent` colours the toggle and =).

- **Keys:** 0–9, decimal point, + − × ÷, brackets, x², √ (which opens a bracket, as on a Casio), C, DEL,
  =. Order of operations as on a scientific calculator: −3² = −9; a number, bracket or √ straight after a
  value multiplies (2(3) = 6), and binds tighter than × and ÷, as on a current Casio (6 ÷ 2(1 + 2) = 1,
  267 ÷ 2π = 42.49...; the rule SR-28 states for algebraic terms; contract CALC-IMPLIED-MULT, Jon 20 Nov 2026);
  missing closing brackets are closed on =, extra ones are an error. After =,
  an operator carries the answer on as "Ans"; a digit starts afresh.
- **A right answer clears it (CALC-CLEAR-ON-RIGHT, Jon, 20 Nov and 14 Dec 2026).** `mfg('question_answered')` (analytics.js)
  announces every answer as the window event `maffs:answered` {correct, more} BEFORE its production gate, so it fires in
  tests; every mounted calculator clears on `correct: true` and never on a wrong answer. A question with several parts
  passes `more: true` on every part but the last (Growth and Decay's sub-questions: CM2 finds k in one part and uses it
  in another), so the working stays until the whole question is finished. `more` is read there and never sent to GA4
  or the Sheet. A game with no `more` clears on each right answer. Tested in `scripts/test-calculator-js.py`.
- **Display:** 10 significant figures, trailing zeros dropped, so 0.1 + 0.2 shows 0.3, never
  0.30000000000000004; 10^10 and over, or under 10^−6, as a×10^n. Divide by 0, √ of a negative,
  unbalanced brackets and 1.2.3 show "Error", never NaN. The engine is a parser, never `eval()`.
- **On the page:** `MaffsCalc.mount(el, {dock: card})` puts a "Calculator" toggle and a panel in the page
  flow, under the answer box. It never covers the question or the answer box; the page may scroll to it.
  Closed at first; it stays open between questions once opened. Five columns of keys at least 44px fit a
  320px phone. Below the dock breakpoint the game hides it while the answer box is hidden (Pythag's tap
  step, and the feedback, §7.6.1), and puts the feedback above it, never below.
- **Wide screens: docked beside the card (Jon, 4 Oct 2026).** When the room right of the `dock` element
  (the question card) holds the panel, it docks there: level with the card's top, sticky while the page
  scrolls, out of the page flow, so opening or closing it never moves the game column. The breakpoint is
  measured, not a fixed media query: room = window width − card's right edge − 12px gap − 8px edge, and it
  docks when that is at least 262px (the narrowest panel whose keys stay 44px), up to 340px wide. For a
  720px column (a 688px card) that is a 1252px-wide page: 1252px windows with overlay scrollbars,
  about 1269px with a 17px desktop scrollbar; 1280px docks either way. Docked, it stays in view through the
  tap step and the feedback; only its toggle goes with the answer box. The constants are
  `MaffsCalc.DOCK`; the dock is in `theme.css` (`.maffs-calc.docked`, `.maffs-calc-host`).
- **The column makes room (Jon, 24 Nov 2026).** If the room right of the card is short of 262px, MaffsCalc narrows the game column (the dock element itself or its nearest centred ancestor with a max-width; a game that docks on its whole screen, as Expected Damage does, has the dock element as the column: GAME-WIDTH PR 6) just enough for the panel to dock, but never below a 640px column (`MaffsCalc.DOCK.colMin`); below that the panel stays in the flow. The cap is set at layout and on resize, never on opening or closing, so the column still never moves when the calculator opens. A game on the shared column (`data-game-width`, canon §7.5.10) has `max-width: var(--game-width)`, which computes to `min(1100px, 100%)`, not a pixel length; MaffsCalc counts that as the column too, so the card and the panel sit side by side inside the shared 1100px (a 1rem-padded game's card is 716px at 1280, 802px at 1366, 876px at 1440 and 1068px at 1920; GAME-WIDTH PR 5, Project Claude, 23 Dec 2026). Every calculator game passes a `dock` element, and `scripts/check-calc-dock.py` checks in CI that each one docks at 1366 × 768 and 1440 × 900.
- **Feedback in view.** A game that carries it shows its feedback without scrolling at 1280×720,
  1366×768 and 1920×1080 with the calculator docked (layout, never a scroll), and on phones; below the
  breakpoint, if the feedback is ever not fully in view after Check, the page glides to it (smoothly,
  instantly under reduced motion).
- **Keyboard:** typed keys drive it only while focus is inside the panel, so typing in the answer box is
  never taken over. Enter on a focused key presses that key; Escape closes the panel.
- **The cursor is already in the box (TYPE-READY, Jon, 31 Dec 2026).** With a mouse or trackpad, `MaffsKeypad.mount` puts the cursor in the first box once the step is on screen (and again when a hidden step is shown), without scrolling the page: so a typed step never needs a click first. Never on a touch screen, never in a box that is hidden, disabled, read-only or already holding text, never taken from a box the student is typing in; `{focus: false}` turns it off, `handle.focus()` asks again. A page that does not use the shared keypad does the same itself; `scripts/check-answer-lock.py` fails a game whose question waits for typing with the cursor elsewhere unless it is on `TYPE_READY_NOT_YET` (shrink-only).
- **Phones: one keypad for the calculator and the answer (Jon, 4 Oct 2026).** On a touch screen
  (`(pointer: coarse)`) below the dock breakpoint the panel is **compact**: 48px keys, a slim display, and once
  open the Calculator toggle gives way to a close key inside the display. `mount(el, {answer: input,
  keepInView, foldInset, onToggle})` makes the same keypad type the answer, so the system keyboard never
  opens (it would cover the question and the diagram). The answer box is read-only with `inputmode="none"`
  and is never focused; tapping it opens the keypad on it. The student taps a display (the calculator's or
  the answer box) to choose where the keys go; the chosen one has a heavier border and a "typing here" tag.
  While the keypad types the answer, only 0-9, the point, DEL and C work (12 characters at most); the
  operators, brackets, x², √ and = are disabled. On open the page scrolls just enough to show the answer
  row, Check and the keypad together. Desktop, a mouse, and the docked calculator are unchanged: the answer
  box takes the physical keyboard as before. The switches are `MaffsCalc.ANSWER`, read live so a test can
  turn each off. Pythag's layout under it (Jon's option B): rounds 1-2 fit 390×844 with the keypad open;
  round 3 may scroll there; everything fits 412×915.
  - **WebKit (found in testing):** to keep focus, and so the keyboard, away, the answer box cancels
    `pointerdown`; WebKit then sends **no `click`**, so a click-only handler would never open the keypad
    on an iPhone. It opens on **`pointerup`** (`click` stays, debounced, for anything without pointer
    events).
  - **Ghost click (found in testing):** opening the keypad moves the page (the game shrinks its figure),
    so the tap's own synthetic click landed on whatever was now under the finger, a key. The answer box
    cancels `touchend`, which stops that click.
  - **Not yet tried on a real iPhone** (Playwright WebKit with touch passes; Jon tests on Android).
- **Nothing is sent:** no analytics event, no storage, no request.
- **Per-mode tagging: an option for later, not built (Jon, 10 Oct 2026).** The tag is per game. Log Laws is
  NOT tagged: its Laws mode is calculator-free multiple choice, and only Solve mode ends on a calculator ("give x
  to 3 s.f."). Tagging one mode would need the shared calculator, badge and check-calculator.py to take a mode
  (the roster value per mode). Higher Power is not tagged either: its answers are higher/lower calls and
  matches, never a value evaluated (Jon's rule: tag only if a correct answer needs a scientific function
  evaluated numerically). Not tagged by ruling: Estimation Golf (estimating is the skill), Equation Builder
  (ln appears only in symbolic moves).
- **Scientific keys (contract SCI-CALC, 9 Oct 2026):** `mount(el, {keys: 'scientific'})` adds a block above the
  basic keys: xʸ (right-associative, binding tighter than a minus on its left: 2^3^2 = 512, −2^2 = −4), ln,
  log (base 10), eˣ, sin, cos, tan and their inverses (each opens a bracket, like √), π and e (2π multiplies),
  and a DEG/RAD key whose mode the display shows (DEG by default). Errors: ln or log of 0 or less, sin⁻¹ or
  cos⁻¹ outside [−1, 1], tan at an odd multiple of 90° (exact for whole degrees) or of π/2, anything not
  finite. `mount()` without it is the basic panel, key for key. A `scientific` game loads the same scripts,
  shows "Scientific calculator required" and mounts with `{keys: 'scientific'}`.
- **Where it loads:** only on games whose roster field is `required` or `scientific`. The roster is not served, so each
  such game includes the script itself; `scripts/check-calculator.py` (CI) fails if a game's include, its
  badge and its roster field disagree, either way, or if any other page loads it.
- **Checked by** `scripts/test-calculator-js.py` (CI): 65 expressions (arithmetic, precedence, x², √,
  brackets, errors, the display), 16 key sequences, the keyboard, the toggle, nothing sent, key sizes
  at 320, 375 and 390px, and the dock beside a 720px column (docked at 1280/1366/1920, sticky, never over
  the column, not docked at 1240 or 390) with five planted dock faults, and the answer target in Chromium and WebKit (touch at 390 and
  320px, mouse at 1280 and 390px) with eight planted answer faults. A game that uses it measures its own
  phone fit with the panel open and closed, typing on the keypad (`verify-just-pythag-it-bruv.py`).

**The phone keypad, `MaffsKeypad` (5 Oct 2026, PR #70; todo §3.21, Jon's ruling (b)).** MaffsKeypad is
the phone keypad for every typed answer on the site, calculator or not: `schools/assets/keypad.js`
(global `MaffsKeypad`), styled in `theme.css` (`.maffs-keypad*`: the calculator's phone keypad, same
panel, five columns, 48px keys). **MaffsCalc composes it**: the answer mode above is MaffsKeypad driving
the answer box (attributes, focus handling, the WebKit `pointerup` and ghost-click handling, the mark,
typing, the fold scroll), with the calculator's own toggle, display and keys; `MaffsCalc.ANSWER` is passed
in as its live switches and its class names are kept. So there is one copy of the answer-box behaviour.

- **Mount:** `MaffsKeypad.mount(el, {targets, keys, maxLength, keepInView, foldInset})`. `targets` is one or
  more inputs; the first is active to begin with, and a tap makes another the active one. Keys: 0-9, the
  point, DEL, C, and a minus where the game asks for one (`keys: {minus: true}`; it types "-" into an empty
  box only). The keys type into the active box only, at most `maxLength` characters (12), firing an
  `input` event each.
- **Touch screens only** (`(pointer: coarse)`, `MaffsKeypad.CONFIG.query`): every box is read-only with
  `inputmode="none"` and never focused, so the system keyboard never opens. With a mouse nothing is drawn
  and the boxes are ordinary inputs (`inputmode="decimal"` unless the page set its own).
- **The active box** has a heavier border and outline plus the "typing here" tag, never colour alone. A box
  narrower than the tag (four in a row on a 320px phone) gets the tag centred on it, its text shrunk so it
  is at most 6px wider than the box each side, so it never lies over the next box, in any font.
- **Where it loads:** any page, whatever its roster Calculator field: it has no calculator in it. A page
  that loads `calculator.js` loads `keypad.js` too (before it); `scripts/check-calculator.py` checks both.
- **Checked by** `scripts/check-keypad.py` (CI): 1, 2 and 4 boxes on touch phones at 320, 375 and 390px
  (keys reach the active box only, DEL and C act on it alone, nothing editable is focused, the length limit
  holds, one box marked and its tag over no other box, 48px keys, no sideways scroll, a box below the fold
  brought into view with the keys, the minus key), ordinary inputs with a mouse, six planted faults.
- **Rollout:** the other typed-answer games (todo §3.21's list) move onto it one game per contract.

---

# 5. Timer Policy

**The per-game lists are in `docs/rules/timer-policy.md`**, which is the maintained copy. The policy
itself:

| **Timer type** | **When it applies** |
| --- | --- |
| Countdown | Recall and recognition games only. **30-second minimum per question.** |
| Count-up | The default. Time feeds the scoring multiplier rather than ending the run |
| Count-up, display only | Shown but not scored |
| None | Games where time pressure would distort the thinking — exploratory, reasoning and puzzle formats |

Escape rooms are not covered by this policy: they run a single 15-minute room clock with a 45-second
penalty per wrong setting. See §11.

---

# 6. Curriculum Coverage

## 4.5 The level reader: `MaffsLevel` (Jon, 12 Oct 2026, contract LEVEL-RESOLVER)

**Every game reads `?level=` through `schools/assets/level.js`, and no other way.** Own-code readers (at least eight shapes in 55 pages) treated `constructor` and `__proto__` as levels, crashed on them, or passed the raw key to the leaderboard and made a stray public board.

```js
var level = MaffsLevel.resolve({ slug: 'index-laws', levels: ['gcse', 'alevel'], fallback: 'gcse', boards: [] });
```

- `levels` equals the roster's levels for the game, mapped through `scripts/roster-levels.json`; a game with no levels declares `levels: ['all'], fallback: 'all'`. `fallback` is the game's current default and is one of `levels`. `boards` (optional) lists keys the game submits that are boards, not levels (`q20`, `gcse-tournament`).
- The `?level=` value is used only if it is a member of the `levels` array (an `indexOf`, never a property lookup, exact case). Otherwise the fallback is returned and, if a level parameter was present, the URL's `level` is replaced with the fallback (`history.replaceState`; other parameters and the hash are kept). Nothing is shown to the student. A page with no level parameter is left alone.
- `MaffsLevel.declared(slug)` returns the declaration. `MaffsLeaderboard.submitScore` refuses (with a `console.warn`) any level a declaring page has not declared as a level or a board; a page with no declaration behaves as before.
- Use the returned key for everything: questions, analytics, leaderboard, personal best.
- The site's level keys are the table in `scripts/roster-levels.json` (§12 LEVELS-ONE-TABLE): year6, ks3, gcse, core, alevel, alevel2, further, level3, level4 (alias l4), and, from 17 Dec 2026, **reception, year1, year2** for the Reception to Year 2 strand (MN-CORE). A game declares them like any other level; none does yet, and index.html has no filter chip for them until the first listed game.
- `scripts/check-levels.py` (CI, every PR) requires: a migrated game's declaration equals its roster levels; the page loads `level.js` and reads `?level` no other way; every internal `?level=` link, sitemap entry and portal card names a level its game serves (a Year 6-only game's card may also list `ks3`, because the portal has no Year 6 filter); `NOT_YET` (games not yet migrated) is reported and may only shrink. `scripts/test-level.py` exercises the module in Chromium (`constructor`, `__proto__`, `toString`, empty, mixed-case, unknown and valid keys; the leaderboard guard).
- A listing that names a level the game does not serve is corrected to match the game; content is never added to make a listing true.

## 6.1 AQA Core Maths Coverage (1350)

**No open gaps as of 8 September 2026.** The three that stood here for months — §3.9, §3.10 and §3.11 —
were all closed by games that were built and shipped without this table being updated.

**6 Oct 2026: §3.8 (critical path) has no listed game while Glorious Gantt is rebuilt** (unlisted under SR-20,
tranche 4 audit). The spec map shows it as "Glorious Gantt Game (being fixed)".

| **Section** | **Topic** | **Coverage** | **Status** |
| --- | --- | --- | --- |
| §3.1 | Analysis of data | Stat Attack, Chart Interrogator, Core Maths Paper 1 | Covered |
| §3.2 | Maths for personal finance | Tax Theft, Core Maths Paper 1 | Covered |
| §3.3 | Estimation | Fermi Lab, Estimation Golf, Estimation Engine | Covered |
| §3.4 | Critical analysis of given data and models | Core Maths Papers 2A, 2B, 2C | Covered |
| §3.5 | The normal distribution | Normal Navigator, Core Maths Paper 2A | Covered |
| §3.6 | Probabilities and estimation (sampling, point estimates, confidence intervals) | Core Maths Paper 2A | Covered (by the practice paper only) |
| §3.7 | Correlation and regression | Correlation or Coincidence, Regression Rumble, Core Maths Paper 2A | Covered |
| §3.8 | Critical path analysis | Glorious Gantt Game (unlisted 6 Oct 2026 while it is rebuilt) | **No listed game** until Glorious Gantt is relisted (todo, its relist checklist) |
| §3.9 | Expectation (incl. Venn and tree diagrams, combined events) | **Expectation Station**, Expected Damage, Given That, Screening Room, Probability Paradox, Core Maths Paper 2B | **Covered** — was listed as a gap until 08/09/2026 |
| §3.10 | Cost-benefit analysis | **Better Value**, Core Maths Paper 2B | **Covered** — was listed as a gap until 08/09/2026 |
| §3.11 | Graphical methods | Graph Sketcher, Core Maths Paper 2C | Covered |
| §3.12 | Rates of change | **Gradient Hunter**, Core Maths Paper 2C | **Covered** — was listed as a gap (as §3.11) until 08/09/2026 |
| §3.13 | Exponential modelling | Growth and Decay, Core Maths Paper 2C | Covered |

**Titles are AQA 1350's own (resolved 3 Oct 2026, Jon's ruling, checked on aqa.org.uk).** This table carried "graph sketching" at §3.4, "hypothesis testing" at §3.6 and rates of change at
§3.11 from March; AQA's are §3.4 Critical analysis, §3.6 Probabilities and estimation, §3.11 Graphical
methods, §3.12 Rates of change. The games moved with them (spec map, todo §1.42): Graph Sketcher to
§3.11, Gradient Hunter to §3.12, the probability games to §3.9. 1350 has no hypothesis testing, so Test
the Claim is not a Core Maths game (it stays mapped at A-Level L1–L3 and HNC LO4).

## 6.2 Spec-Map Gaps

**None open as of 8 September 2026.** This section listed four for months after the games that
closed them had shipped. The four, and what closed them, are in §8.1.

## 6.3 Unit 4002 Scheme of Work (14 weeks)

| **Week** | **Topic** | **Games** |
| --- | --- | --- |
| 1 | Algebraic Foundations | Index Laws, Quadratic Factoriser |
| 2 | Trigonometry | Trig Worms, Trig Wars |
| 3 | Complex Numbers | Complex Converter |
| 4 | Functions & Graphs | Sequence Solver, Graph Sketcher |
| 5 | Statistical Methods | Chart Interrogator, Normal Navigator, Stat Attack |
| 6 | Matrices | Matrix Crunch |
| 7 | Consolidation I | All |
| 8 | Differentiation I | Differentiation Duel |
| 9 | Differentiation II | Differentiation Duel (Level 4 tier) |
| 10 | Integration I | Integration Duel |
| 11 | Integration II | Integration Duel, Partial Fractions Duel |
| 12 | Consolidation II | All |
| 13 | Vectors & Mechanics | Component Crusher, SUVAT Selector |
| 14 | Numerical Methods | Estimation Golf, Fermi Lab |

---

# 7. Technical Reference

## 7.1 Platform Principles

- Everything a student plays is free, forever. No subscriptions, no freemium, no ads, no sign-up: nothing on maffsgames.co.uk is held back for anyone who pays. Teachers may buy offline convenience versions of free content (e.g. printable escape-room packs); the online version stays free and identical. Paid packs are sold through an external marketplace first; nothing paid is sold or linked from maffsgames.co.uk without Jon's approval.
- No sign-up required — zero friction for students
- Gameplay event data may be logged to analytics backend — no PII collected. All collection disclosed in privacy page. No additional collection without Jon's approval.
- Curriculum aligned — every game maps to AQA/Edexcel/BTEC spec
- Single-file HTML games — no build step, no external runtime dependencies
- Minimum 40–50 questions per game
- Mathematical notation via KaTeX only — no ASCII approximations (scope: see 7.1.1)
- Answer matching via `dataset.val` always — never compare rendered HTML strings
- Session-length controls use `MaffsSession` (`schools/assets/session-length.js`) — never
  hand-roll one, the same pattern as `MaffsOptions` for answer options
- **Marking by structure, not value (audit class 4): the ACCEPTED-list pattern** (Equation Builder, PR #49,
  5 Oct 2026). When a game assembles an answer from tiles or steps, correctness is decided once, offline, by a
  verifier: it enumerates every well-formed answer the student can build, classifies each with SymPy (SR-13:
  equal value, or the same solution set and not an identity; per-question exceptions recorded in the verifier
  with a one-line reason), and writes the accepted list into the page as data. The game only looks answers up;
  it never compares slot by slot or evaluates anything. The verifier fails CI if the page's lists differ from
  what it computes, if a key is not in its own list (an unbuildable key), or if an accepted answer uses a tile
  tagged as a distractor (SR-4 applied to tiles). `scripts/verify-equation-builder.py` is the reference;
  linear-equation-solver and angle-ace reuse the pattern in their own contracts.
- **Teaching a method step by step: the staged-method pattern** (Simultaneous Solver, PR #83, 6 Oct 2026).
  When marks are lost in the method, not the answer, the game asks for each step in turn and marks each one:
  every step needs an answer before the next appears; a right step moves straight on; a wrong step shows its
  reason (the misconception made visible, such as the letter doubling instead of vanishing, or the working term
  by term) and waits for `MaffsNext`, then play continues from the correct values, so one slip costs one mark.
  Marking follows SR-13: any valid step scores, a valid but clumsier one scores with the neatest shown, x0 is
  blocked. Stages that add one step at a time are modes (`mode` on every event), each with its own board.
  The bank is generated offline by a seeded script to rules (`scripts/gen-simultaneous.py`), and a verifier
  recomputes every answer, holds every rule, marks every possible answer to the marked step in Chromium, and
  plays a whole problem on MaffsKeypad at phone sizes. A step that builds an answer from tiles (Stage 5, to
  come) uses the ACCEPTED-list pattern above. `scripts/verify-simultaneous-solver.py` is the reference.
- The teacher feedback line uses `MaffsInvite` (`schools/assets/teacher-invite.js`, Jon, 4 Oct 2026):
  one small line, "Using this with a class? I'd love to hear how it went. — Jon", linking to
  `/feedback/?type=classroom&game=<slug>` in a new tab. **It sits on the results screen (Jon, 5 Oct 2026,
  PR #73)**, where a teacher has just seen the class play; the start-screen placement of 4 Oct is retired.
  Every roster game has one empty mount point (`<p id="teacherInvite">`) and ONE
  `MaffsInvite.mount(el, '<directory name>')` call. A game's slug is in exactly one of four lists in
  `scripts/check-teacher-invite.py`:
  - **RESULTS:** the mount point sits inside the named results container, after its last control row.
  - **FUNCTION_ROUTE:** a game that rebuilds its end screen (`innerHTML`). It moves the line in with
    `MaffsInvite.place(parent[, before])` at each end state. Today: chart-interrogator, factor-theorem,
    prisoners-dilemma, log-laws.
  - **START_SCREEN, with a reason:** constructions-lab and trig-wars have no results screen.
  - **PENDING, with a content hash:** a game mid-rebuild.

  The escape-room engine mounts it on the end card `finish()` rebuilds, for a win and a loss; /leaderboards/
  mounts it with no game (`null`). **Rule:** the line is never inside a flex row or grid, never between an
  answer input and its keypad, and reads at 4.5:1 or better. It inherits the page's text colour (no
  opacity, no new tokens); a page whose colour does not read on its card sets an existing colour on the
  mount point (Estimation Golf: `var(--ink)` on its cream card). A new game adds the mount point, the
  call and its list entry. `scripts/check-teacher-invite.py` (CI) fails a missing or misplaced mount, a
  wrong slug or altered wording. It plays every function-route end state and every live room to a win
  and a loss in Chromium at 390 and 1280px. /feedback/ reads `?type=` and `?game=` (a bare escape-room name maps to
  `escape-room:<name>`; an unknown value is ignored).
- Mixed prose and maths renders through `MaffsText` (`schools/assets/mathtext.js`) — never
  pass prose to K()/`katex.renderToString()` whole. Math mode drops inter-word spacing, so a
  string that mixes English words with a symbol or two ("Find the angle between \(\mathbf{a}\)
  and \(\mathbf{b}\).") must wrap only the maths in `\( \)`; a string that is maths throughout,
  with no prose at all, keeps going straight to K() unchanged. Checker tier 4 layer A's B7 rule
  enforces this (component-crusher, factor-theorem, test-the-claim, 27 Sep 2026).
  **The rule the fix batches apply (2 Oct 2026, to-do §1.31):** text rendered through KaTeX, by
  any wrapper (`K`, `rk`, `rkStr`, `tex` …), is either pure maths, or marks its maths with `\( \)`
  and goes through `MaffsText`. B7 now checks every render site, not just K().
- Two options are never equal in value unless the question's ask names the form that tells
  them apart. `MaffsOptions.build()` and `dataset.val` compare strings, so √50 and 5√2 both
  reach the student and only one is marked right (coordinate-geometry-dash:233). Checker tier 4
  layer A's B11 rule enforces this with one shared SymPy parser, `bank_common.parse_value()`. It
  reads "20–40" as a class interval, j in a phasor's e^{jθ} as the imaginary unit, and an integer
  written straight before \frac{p}{q} as a mixed number. `\text{}` parts are compared as words:
  two options are equal only if their `\text{}` parts match exactly and the rest is equal in
  value, so "1 Nm clockwise" ≠ "1 Nm anticlockwise" while √50 cm = 5√2 cm. A deliberate form
  question is listed in `scripts/checker-allowlist.json` (`b11_form_questions`) with its ask
  quoted (2 Oct 2026).
  **What B11 compares since contract F0 (7 Oct 2026).** Before it, `parse_value` returned None for
  several shapes and B11 skipped the pair, so tranches 5 and 6 found key-equal options it had passed.
  All of these are exact (Fractions and SymPy; no floating tolerance in any of them), and each is a
  fixture in `scripts/test-bank-common.py` (CI, Tier 4 layer A) taken from the audit item that showed it:
  - **juxtaposition** is multiplication in a mathematical option (2xe^{-y}, x^2 e^x, gT); never in
    prose: a word standing on its own ("22.5 m vs 22.5 m"), a common word, or a function the parser
    does not model leaves the option unparsed;
  - **`\binom{n}{r}`**; **trig, log and exp of constants**, in degrees where the text says ° (12 cos 0° = 12);
    a value shown with its rounding ("10 cos 30° = 5√3 ≈ 8.66 N") is its exact part; an equation of
    constants without one ("1! = 1") is a statement, not a value;
  - **SI prefixes** on a unit in `\text{}` (5 kW = 5000 W; 5 kW ≠ 5 kN);
  - **vectors** (`pmatrix`) are compared up to a non-zero scalar when the item asks for an eigenvector or
    a direction (its text says so, or the game asks it of every item: `VECTOR_DIRECTION_GAMES` in
    `bank_common.py`), otherwise entry by entry;
  - **angles** (r∠θ) are compared as complex numbers, so θ mod 360° and −r at θ + 180°, unless the item
    states a range ("positive", "principal", "−180° < θ ≤ 180°"): then r and θ exactly;
  - **Boolean expressions**, in a game listed in `BOOLEAN_GAMES`, by their full truth tables
    (juxtaposition AND, + OR, overline/′/¬ NOT), so AB + BC = B(A + C).
  Its first run flagged 42 new pairs in 9 games: 28 already in the findings register (each ledger entry
  carries its `register` id), 14 filed as `<slug>-f0-NNN`. All are ledgered as known; a new one fails CI.
- **No dash before a number, a variable or a minus sign** (Jon, 3 Nov 2026, contract DASH-MINUS): "never put a dash
  directly before a number, a variable or a minus sign in text students read; use a colon or rephrase." An em dash, or
  an en dash with a space before it, reads as a minus there ("Victor is wrong — x = 625" reads as −x = 625); "£" counts
  as a number, and so does a value filled in at run time. An unspaced en dash between two numbers is a range and stays
  ("1–3"). Where a hit is one option of an answer set, every option's separator changes with it, so the key never stands
  out by its punctuation. `scripts/check-dash-minus.py` (CI) fails one in any student-facing file. Reason: §12, DASH-MINUS.

### 7.1.1 Scope of the KaTeX rule — expressions, not unit symbols

Confirmed 22 Sep 2026.

"KaTeX for all mathematical notation" is scoped to **expressions**: equations, fractions,
surds, and multi-term formulas. These must render through KaTeX.

A **bare unit superscript or subscript** — `cm²`, `m³`, `m/s²` — may remain plain Unicode.
It is not the ASCII-fallback case the rule was written against, and typesetting unit
symbols through KaTeX buys a student nothing. This exempts `unit-converter`'s 303
instances from rewrite.

A **student's handwritten working** is not typeset either: RTFQ's answer papers (RTFQ-PAPER, 30 Dec 2026) write it in a
handwriting face with stacked fractions and real minus signs; the printed question stays KaTeX.

The line is what the character is *doing*, not which character it is. `v² = u² + 2as` is an
expression and must be KaTeX. The `²` in `45 m²` is a unit and may stay as it is.

**A function's argument is always in round brackets** (Jon, 27 Nov 2026: "Id like it to be the standard approach
always please"; contract FUNCTION-BRACKETS). Every function name (sin, cos, tan, sec, cosec or csc, cot, their powers
such as sin², their inverses sin⁻¹ and arcsin, ln, log, log with a base, exp) is followed by its argument in round
brackets, in every question, option, answer, working line, hint, table, label and caption, single letters and angles
included: `\sin(4x)`, `\sin(\theta)`, `\sin(30^\circ)`, `\sin^2(x)`, `\sin^{-1}(0.5)`, `\ln(2x)`, `\log(50)`,
`\log_{2}(8)`, `\ln(|x|)`. A tall argument (a fraction) takes `\left( \right)`: `\cos\left(\dfrac{\pi}{3}\right)`.
"sin 4x" can be read as (sin 4)x; the bracket leaves no doubt. A function named as a word ("the sin key", "Take ln of
both sides") is not an argument and is left alone. Where an answer's TeX changes, its option and its `dataset.val`
change together, so marking is unchanged. `scripts/check-katex-pages.py` (CI, "KaTeX on load") fails any TeX function
name followed by an argument without its bracket, in every page, game, room, data file and bank generator, with five
planted forms that must fail on every run.

**Still to re-check against this narrower scope:** `estimation-golf` and `estimation-engine`
were queued as category B offenders on the wider reading. Some of their instances may turn
out to be units rather than expressions, so re-check each before queueing either for work.

**The audit that produced this rule** (22 Sep 2026) found raw Unicode notation in 17 games,
in three sub-classes:

| Sub-class | Games | Shape |
| --- | --- | --- |
| A — loads KaTeX, never calls it | `unit-converter`, `coordinate-geometry-dash`, `normal-navigator`, `probability-paradox` | CDN tags present, zero `katex.render` calls; `coordinate-geometry-dash` even styles `.katex` selectors that can never match |
| B — no KaTeX at all | `suvat` ✅fixed, `scale-factor-scaling` ✅fixed, `estimation-golf`*, `estimation-engine`*, `52dle`, `prime-or-composite`, `fraction-equivalence`, `trig-worms`, `trig-wars` | notation authored as Unicode throughout |
| C — KaTeX for options, raw for explanations | `differentiation-duel`, `integration-duel`, `index-laws`, `proof-builder` | options are correct LaTeX; the `exp`/working string is assigned via `.textContent`, so it can never render |

\* pending the 7.1.1 re-check above.

`games/suvat/` is the **reference implementation** of the fix. Categories A, B and C are
worked **one game at a time, each played through before the next** — never as a sweep.
Sweeps `96381d74`, `76514c70` and `4b3d7d3` are precisely why.

**A game's CSS never reaches into KaTeX's spans** (Jon, 7 Nov 2026, contract PIZZA-CARDS): on a page that loads KaTeX, no rule whose selector ends in a descendant `span` or `*` sets `display:block` (it stacks a formula's own spans; use a child combinator, `.card > span`), and `scripts/check-katex-css.py` fails any that does, on every pull request.

### 7.1.2 Marking tolerances — never wide enough to accept a named wrong answer

Ruled by Jon, 1 Oct 2026.

**A tolerance must never be wide enough to accept a named wrong answer. A scale-based band is
capped below half the gap to the nearest one.**

- **What counts as a named wrong answer:** a specific value a student reaches by a specific
  mistake. A "wrong" value equal to the key is not wrong, and does not cap anything. The two
  worked examples, both ruled by Jon on 1 Oct 2026, are below.
- **Why the cap is below half the gap:** no single typed value can then be marked correct against
  the key and also equal the wrong answer, or sit nearer to it. A student who read the wrong line
  is never told they were right.
- **A value read from a table of exact values is marked exactly,** with a floating-point guard
  only. Equivalent forms such as 35.5 and 35.50 are the same number. A value estimated from a
  drawn graph takes a scale band (2.5% of the axis span, twice that for a difference of two
  readings), capped as above.
- **Every number-line placement snaps to a grid containing every target, is marked by exact match
  through `MaffsNumberLine`, and offers step buttons on phones** (Jon, 5 Oct 2026: Negative Number
  Line's ruling (a), then his ruling on the resit audit's Decimal Detective F4).
  `MaffsNumberLine.placementCorrect({placed, target, mode: 'snapped'})` (`schools/assets/number-line.js`,
  1e-9 guard only): a band of a grid step or more would accept a neighbour, a named wrong answer.
  There is no other mode: 'continuous' (a freely dragged marker marked by a band) was removed, and any
  mode but 'snapped' throws, so no game can bring a tolerance band back through the helper. ◀ ▶ step
  buttons (at least 44px) and the arrow keys move a placed marker one grid step, so a phone reaches every
  position. Decimal Detective's marker shows no value until Check (F4: a live readout gave the answer
  away); Negative Number Line's marker label is a separate question for Jon. Held in CI by
  `scripts/verify-negative-number-line.py` and `scripts/verify-decimal-detective.py`.

**Worked example 1, box plots** (Chart Interrogator).
- **For a median:** the other group's median, and the box's own Q1 and Q3 (an edge read for the
  median line).
- **For an IQR:** the other group's IQR, and either group's range (the range given for the IQR).
- **Effect:** no median is capped. The IQR is capped in 8 of 10 plots.

**Worked example 2, cumulative frequency** (Chart Interrogator).
- **For a quartile:** the other two quartiles, and the quartile's own position on the cumulative-
  frequency axis: n/4, n/2 or 3n/4. This is the position given for the value, the classic
  cumulative-frequency misconception.
- **For the IQR:** the position difference n/2, and the axis range.
- **For the benchmark count:** its complement, n − count (the count read off the curve without
  subtracting it from n).
- **Effect:** only CF5's median is capped, from ±1.5 to ±1.047. Its true median of 37.9 sits 2.1
  from n/2 = 40. Every pixel-measured reading of the drawn curve still passes.

**Where it came from.** Chart Interrogator's box plots took the 2.5% / 5% band on 1 Oct 2026
(todo §1.16). In 7 of 10 plots, the 5% IQR band then held the other group's IQR, so measuring the
wrong box was marked correct.
- `capTol()` in `games/chart-interrogator/index.html` is the implementation for both examples.
- `scripts/verify-chart-interrogator.py` (in CI) recomputes every band. Its self-test puts a band
  back uncapped and must fail.

### 7.1.3 Money answers — the format standard

Ruled by Jon, 2–3 Oct 2026.

**A typed money answer is compared with the key as a number first. Its written form is then checked
separately, and a wrong form is never a mark.**

- **Pence answers are written to exactly 2 d.p.:** £114.40, never 114.4. **1 d.p. is never accepted**,
  and neither are 3 or more.
- **A whole number of pounds needs no .00:** 3050 and 3050.00 are both right. 3050.0 is the wrong form.
- **Right amount, wrong form → the format check, not a mark.** The step is not marked right or wrong,
  no penalty or analytics event is recorded, and the student is told: "Right amount, but money always
  has two decimal places. In the exam, £1250.7 loses the mark. Fix it and resubmit." (with their own
  figure). The corrected resubmission is marked correct.
- **Wrong amount → marked wrong as normal.** No tolerance band: a penny out is wrong.
- **Keys are exact to the penny**, worked from the figures the student can see (never unrounded
  internals); where the maths rounds, the question says "Give your answer to the nearest penny" and the
  key rounds half up. Worked answers are shown in full money form (£30,432.00, £1,133.33).
- **Where it came from.** Jon's 2 Oct ruling that "whole pounds" are fine was misread as "round money
  answers to whole pounds" (todo §1.36's tax-theft line, corrected 3 Oct 2026). It means only that a
  whole-pound amount needs no .00.
- **A leading £ or € is optional** (Jon, 3 Oct 2026): £12.34 and 12.34 are the same answer. A money input
  is `type="text" inputmode="decimal"`, because a `type="number"` input silently empties on a typed £.
- **The currency sign is shown in the box** (Jon, 9 Nov 2026): every money input shows a fixed £ or € inside
  its left edge, made by `MaffsAnswer.moneyInput()`, and a £ typed as well is still accepted.
- **A unit the number is typed in is shown after the box** (Jon, 14 Dec 2026; UNIT-AFTER, 17 Dec 2026): `k` for
  thousands of pounds, `p` for pence, `×100`, drawn inside the box's right edge by `MaffsAnswer.unitAfter(input, text, words)`,
  the same wrapper as the £ (so `£ [ ] k` is both calls). It marks nothing; the key is unchanged.
- **Implementation, REQUIRED for every typed numeric answer:** `MaffsAnswer` in
  `schools/assets/answer.js` (3 Oct 2026). No game marks a typed number with its own code or a
  tolerance band. It reads the raw typed string, never a number the game parsed (114.4 and 114.40 are
  the same number, not the same answer), and returns `'correct'`, `'wrong'`, `'format'` or
  `'unreadable'`. `'format'` and `'unreadable'` are never marked: no score change, no penalty, no
  analytics event; the game shows `MaffsAnswer.message(...)` and the student resubmits.
  - `money(raw, key)`: this section's rule. Key in pounds (or euros) at the penny.
  - `decimal(raw, key, dp)`: **the question states its precision** ("Give your answer to 1 decimal
    place") and the key is the exact answer rounded half up to it. Any form equal in value is correct
    (2.5 and 2.50). A value that rounds to the key but isn't equal to it is `'format'`, with the words
    "Right value, but the question asks for 1 decimal place. In the exam, 333.33 loses the mark. Fix it
    and resubmit." (with the student's own figure). Anything else is wrong.
  - `exact(raw, key)`: an answer that needs no rounding (whole-number ratios, integer scale factors).
    Equal in value or wrong; nothing is `'format'`, since no precision was asked for.
  - `fractionOrDecimal(raw, num, den, dp)` (7 Oct 2026): the key is the exact fraction num/den, and the
    question accepts it as a fraction or as a decimal to its stated precision. A typed fraction (a/b, a
    sign on either part, any equivalent form: 3/7, 15/35) is read exactly by `fraction(raw)` and is
    correct or wrong, never `'format'`. Anything else goes to `decimal()` against num/den rounded half up,
    in integers, to dp places. `decimal()` and `exact()` still read no fractions.
  - `message(..., {sf: n})` names significant figures where the question states them (the marking is
    still at its dp places); `{fraction: true}` asks for "a fraction or a decimal" when unreadable.
  - **A question whose exact answer doesn't terminate must state its precision.** An unstated
    rounding is a key bug, not a marking choice.
  - Users: `tax-theft` (keys in pence; `moneyResult()` is now a one-line adapter, kept so its
    verifier's self-test can still patch it), `split-it`. The other money games move onto it under
    todo START (now in `docs/history/todo-done.md`) item 5. `scripts/test-answer-js.py` (CI) tests every outcome, and shows `money()`
    equal to tax-theft's old rule on every string a `type="number"` input can pass.
  - **Any typed money answer gets a money box (MONEY-ANSWERS, 11 Nov 2026).** A typed answer that is an amount of
    money gets `MaffsAnswer.moneyInput()` whichever marker the game uses. `decimal()` and `exact()` take
    `opts.currency` (`'£'` or `'€'`) and then accept one leading sign of that currency, exactly as `money()` does; the
    other currency's sign, or a second sign, is unreadable. A game that reads a money answer itself (`parseFloat`)
    reads it through `MaffsAnswer.parse()` instead. `scripts/check-banks.py` fails a page with money answers by any
    route (`money(`, a currency passed to `decimal(` or `exact(`, a `unit:'£'` or `'€'` question) that never calls
    `moneyInput(`.
  - **Every typed numeric answer is a text box (ANSWER-BOX-TEXT, Jon, 15 Nov 2026).** `<input type="text">`, never
    `type="number"`: a number box changes on its arrows or the mouse wheel (Graph Sketcher's table marked and wiped the
    answer), and it empties on anything it cannot parse ("1,000", a £), so `MaffsAnswer` would receive "" and could
    never give its `'format'` message. On a phone the box takes `inputmode="decimal"`, or `MaffsKeypad` with
    `{minus: true}` where the answer can be negative (the iPhone's decimal keypad has no minus key). A value read outside
    `MaffsAnswer`'s marking goes through `MaffsAnswer.parse` first, so junk is refused. Held by
    `scripts/check-answer-inputs.py` over `games/` and `schools/assets/`; the escape-room engine's "Or type the setting"
    box is outside it by design (it sets an instrument and is never marked on change).

### 7.1.4 UK tax, NI and student loan rates in use

Ruled by Jon, 3 Oct 2026.

**Teaching year: 2025/26.** Every game that states or uses UK income tax, National Insurance or a
student loan uses the 2025/26 figures below, for England, Wales and Northern Ireland (never Scottish
rates).
**Why 2025/26, not the current tax year:** exam papers are set well before the tax year they are sat
in, so the June 2027 series most likely uses 2025/26 figures.

**The April rule: each April, advance the teaching year by one** (2025/26 → 2026/27 in April 2027;
Jon, 3 Oct 2026). Jon has a yearly 1 April calendar reminder, and CI enforces it: `scripts/uk_rates.py`
holds `REVIEW_BY` (now 30 April 2027), and `scripts/check-tax-year.py` warns from 1 April and fails
after `REVIEW_BY` until the year is advanced. Advancing is one PR: `TEACHING_YEAR`, `REVIEW_BY` and
the figures in `scripts/uk_rates.py`, this table, and every game `check-tax-year.py` registers.

| Figure | 2025/26 | Source |
|---|---|---|
| Personal allowance | £12,570 | [Rates and thresholds for employers 2025 to 2026](https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2025-to-2026) |
| Allowance taper | −£1 for every £2 of adjusted net income over £100,000; zero at £125,140 and above | [Income over £100,000](https://www.gov.uk/income-tax-rates/income-over-100000) |
| Basic rate, 20% | the first £37,700 of **taxable** income | employers 2025 to 2026 (above) |
| Higher rate, 40% | taxable income £37,701 to £125,140 | employers 2025 to 2026 (above) |
| Additional rate, 45% | taxable income above £125,140 | employers 2025 to 2026 (above) |
| Employee Class 1 NI, primary threshold | £12,570 a year (£242 a week, £1,048 a month) | employers 2025 to 2026 (above) |
| Employee Class 1 NI, upper earnings limit | £50,270 a year (£967 a week, £4,189 a month) | employers 2025 to 2026 (above) |
| Employee Class 1 NI, main rate | 8% between the primary threshold and the upper earnings limit | employers 2025 to 2026 (above) |
| Employee Class 1 NI, above the UEL | 2% | employers 2025 to 2026 (above) |
| Student loan, Plan 1 | 9% above £26,065 a year | employers 2025 to 2026 (above), "Student loan and postgraduate loan recovery" |
| Student loan, Plan 2 | 9% above £28,470 a year | employers 2025 to 2026 (above) |
| Student loan, Plan 4 | 9% above £32,745 a year | employers 2025 to 2026 (above) |
| Student loan, Plan 5 | no 2025/26 threshold: repayments began April 2026 | [What you pay](https://www.gov.uk/repaying-your-student-loan/what-you-pay) (rate 9%) |
| Postgraduate Loan | 6% above £21,000 a year | employers 2025 to 2026 (above) |

- The bands apply to **taxable** income (salary minus the allowance), so the basic band does not widen
  when the allowance tapers (canon §7.1.3's tax-theft, todo §1.36).
- **One copy in code:** `scripts/uk_rates.py`. Verifiers import it, as statistics verifiers import
  `stats_common.py`; none restates a rate. `verify-tax-theft.py`, `verify-core-maths-paper1-tax.py`
  and `verify-better-value-tax.py` use it.
- **gov.uk's "What you pay" page always shows the current year's thresholds** (2026/27 when checked),
  so take a teaching year's figures from that year's "Rates and thresholds for employers" page.
- **Checked in CI:** `scripts/check-tax-year.py` registers every game that states or uses UK tax, NI
  or student loans. A game that does so without being registered fails, so does a registered game
  that states a tax year other than the teaching year, and so does the April rule above.

### 7.1.5 Better Value content rules: reading a threshold claim

Ruled by Jon, 15 Oct 2026 (contract BV-RULINGS).

**"Becomes … after N" and "only after N" name the switch point. "If" and "worth it when" state a
sufficient condition.**

- **Switch point** ("X becomes better value after N", "X is better value only above N"): true only
  when N is the break-even itself: "after N" or "above N" means X is first strictly cheaper at N + 1, "from
  N" means at N, and "approximately N" means N is within ±0.1 of the crossover. A threshold past the
  break-even makes the claim false. A wrong threshold option in this form needs no other wording, though "only" may be added
  to make the claim plain.
- **Sufficient condition** ("X is better value if you buy N or more", "X is worth it when you use it at
  least N times"): true whenever every count it covers is past the break-even, so a threshold past the
  break-even is **true**. A wrong option in this form must either reach below the break-even or say
  "only" (better-value-s1-001).
- **Checked in CI:** `verify-better-value-claims.py` reads every crossover claim as a switch point;
  `verify-better-value.py`'s BREAK_EVEN check fails a sufficient-condition option that is true as written.

### 7.1.6 The UK day

Ruled by Jon, 14 Dec 2026 (contract UK-DAY).

**A daily mode's content and its day turn over at midnight in Europe/London for everyone, whatever the
device's own time zone or clock says.**

- A daily mode reads the day only through `schools/assets/uk-day.js` (`MaffsDay`: `ukDate`, `ukParts`,
  `addDays`, `daysBetween`, `msToNextDay`), loaded before the page's own script. A page does not work out a UK
  date, a "yesterday", a puzzle number or a countdown to midnight from the device's own calendar.
- The clock-seed scan (`check-site.py`, Tier 2) has no per-game exceptions for daily games: a daily page that reads
  the clock for its seed fails the Gate, and an exception that allows nothing fails too (unused exception).
- A stored key format (a save key, a board name) keeps its existing form; the day inside it is the UK day.
- Checked in CI: `check-site.py`'s clock-seed scan and its plants; `verify-equatle.py`'s check that London, Auckland
  and Toronto devices show the same puzzle, number and key.
- Reason: Equatle's daily puzzle followed the device's own date, so a student abroad or with a wrong clock got another
  puzzle, save key and streak; three other daily games each kept their own copy of the UK-date code.

### 7.1.7 Typed algebra answers: MaffsExpr

Built under contract FREE-TEXT (Jon approved the spec 15 Dec 2026); The Bracket Factor is the first adopter and stays unlisted until Jon plays it.

**A game that asks for an expression takes it typed, in one box, through `schools/assets/expr-input.js` (`MaffsExpr`), never from bracket-shaped number boxes.**

- `MaffsExpr.mount(host, {keypad, button, onSubmit})` draws the box, a live read-back in KaTeX built from the parsed tree (never from the raw text) and, on a touch screen, `MaffsKeypad` with `{algebra: true}`. `parse(text)` reads whole-number coefficients, one letter, + and -, times as `*`, `×`, `·` or implied, round brackets, powers up to x³, unary minus; anything else is refused with a short plain reason.
- `mark(parsed, {target, form, slips, generic, formatWhy})` marks by value first, then by form: `expanded`, `expanded-simplified`, `factorised`, `fully-factorised`. "Expand" accepts uncollected terms; "expand and simplify" does not (Jon, 15 Dec 2026). A right value in the wrong form is `format`, never wrong; a bank's named slips are matched by polynomial.
- **Keys on every device (EXPR-KEYS, Jon, 18 Dec 2026):** with `keypad: true` a row of x (the game's letter), x², ( and ) sits under the box on non-touch screens too (hidden on `(pointer: coarse)`, where MaffsKeypad's keys are); a key types at the cursor and the focus stays in the box. `setTarget(poly, form)` shows "For x squared, press x² or type x^2." when the answer has a power of 2 or more and is not a factorised form (brackets hold no square). "x2" stays unread.
- An unreadable entry is `none`: it shows its reason, is never marked and never counts as an attempt; the Check button waits for an entry that reads. Nothing typed is ever sent.
- Checked in CI: `scripts/test-expr-input.py` (every answer of The Bracket Factor's bank typed several ways, every form and reason, five planted faults) and `scripts/check-keypad.py` (the algebra keys).

### 7.1.8 Searching the game cards: MaffsSearch

One rule decides which cards a search shows: `MaffsSearch` in `schools/assets/search.js` (SEARCH-KEYWORDS, Jon,
4 Nov 2026; made forgiving by NEW-LOOK-A3, 10 Dec 2026). The portal's `applyFilters()`, `MaffsCardFilter`
(`card-filter.js`, used on /essentials/) and the feedback page's game menu all call it; no page keeps a rule of its own.

- **The exact pass, `MaffsSearch.match(card, query)`:** the haystack is the card's text plus its `data-keywords`
  (written from `data/games.json` by `scripts/apply-meta.py`, held there by `scripts/check-meta.py`). Query and haystack
  are tidied the same way: lower case, no accents, "%" read as "percent", "&" as "and", other punctuation as a space,
  and -ize, -izing, -ization, -ized read as -ise, -ising, -isation, -ised. Every query word must be found. A word of 3
  letters or fewer must be a whole word, or that word plus "s", "e" or "es" ("sin" finds "sine", not "using"); a longer
  word may sit inside another, and one ending in "s" also matches without it ("circles" finds "circle"). A word or
  phrase in `SYNONYMS` is also found by any other name in its group, as a whole word. An empty query matches every card.
- **The fuzzy pass, only when the exact pass finds nothing:** a word of 5 to 7 letters may be 1 edit from a word on the
  card, one of 8 or more 2 edits (a letter added, dropped or changed, or two neighbours swapped); shorter words stay
  exact. `MaffsSearch.filter(cards, query)` returns `{cards, fuzzy}`, and a page that gets `fuzzy: true` says "Did you
  mean one of these?".
- **Order:** cards whose title has a query word, or another name for it, come first; then the rest, each part in the order given.

## 7.2 KaTeX Reference — Common Patterns

| **Pattern** | **LaTeX** | **Output** |
| --- | --- | --- |
| Log base a | `'\\log_a(b)'` | log_a(b) |
| Natural log | `'\\ln x'` | ln x |
| Inline fraction | `'\\tfrac{1}{2}'` | 1/2 |
| Display fraction | `'\\dfrac{a}{b}'` | a/b |
| Square root | `'\\sqrt{x}'` | sqrt(x) |
| Cartesian (Further Maths) | `'a + bi'` | a + bi |
| Cartesian (Level 4) | `'a + bj'` | a + bj |
| Exponential form | `'r e^{i\\theta}'` | re^(itheta) |
| Polar (Level 4) | `'r\\angle\\theta'` | r angle theta |
| 2x2 matrix | `'\\begin{pmatrix} a & b \\\\ c & d \\end{pmatrix}'` | matrix |
| Column vector | `'\\begin{pmatrix} x \\\\ y \\end{pmatrix}'` | column vector |

### Answer Matching — Critical Rule

```js
// ALWAYS use dataset.val — NEVER compare innerHTML or rendered KaTeX
btn.dataset.val = latexString;
if (b.dataset.val === q.correct) { /* correct */ }
```

## 7.3 Standard Scoring Formula

```
score = max(1, round((BASE - penalty) * multiplier))
penalty = guesses * G_COST + hints * H_COST
multiplier = 1 / (1 + T_K * ln(1 + seconds))
```

Logarithmic time decay — fast solves rewarded, slow solves not catastrophically punished.

## 7.4 Branding Assets

| **Asset** | **Path** | **Notes** |
| --- | --- | --- |
| Full logo | schools/assets/m_plus_logo.svg | Navy M with white plus, two teal bars |
| Favicon | schools/assets/favicon.svg | Icon-only mark on navy rounded rect |
| OG image | schools/assets/og-image.png | 1200x630 PNG (converted from SVG) |

## 7.6 Advancing to the next question

Added 22 Sep 2026. **This supersedes the earlier "a wrong answer holds ~4.5s" rule**, which was an
interim fix and is retired — do not reintroduce a fixed wrong-answer timer.

- **A correct answer advances briskly** on whatever short delay the game already uses. A student who
  got it right should not be held up.
- **A wrong answer shows a `Next →` control and waits for the student, with no timer.** They decide
  when they have read it; however long they take, the game stays where it is. Jon, 27 Nov 2026: it
  gives them time to check where they went wrong and write the correct method down before moving on.
  (The 20s auto-advance fallback of 22 Sep 2026 is retired, contract NEXT-NO-FALLBACK. `fallbackMs`
  stays in the helper for test harnesses only; no page passes it, and `scripts/test-next-control.py`
  fails on one that does.)
- **A right answer that reveals something new on screen (a drawn result, a graph, a worked line the
  question did not show) waits for Next as a wrong answer does; a right answer that only confirms
  keeps its brisk delay.** Jon, 27 Nov 2026, for d by dx? Why?'s gradient function.
- **Any pause must have something on screen worth reading.** A pause with only "WRONG!" behind it is
  worse than no pause — it wastes the student's time and teaches nothing. Show the working, the
  step, or the misconception before handing over to the control.

Use the shared helper, do not hand-roll it:

```js
// after showing the working on the wrong path
MaffsNext.wrong({ mount: someElement, onAdvance: loadQuestion });
// and at the top of the load-next-question function
if (window.MaffsNext) MaffsNext.clear(someElement);
```

`schools/assets/next-control.js`, loaded alongside the other shared assets.

MaffsNext.wrong() brings Next into view itself (MaffsScroll.reveal); pass keep: the reason element so its top stays on screen.

**What the helper guarantees** (1 Oct 2026; `scripts/test-next-control.py`, in CI):

- **A 3-second floor.** For `MaffsNext.FLOOR_MS` (3000ms) after `wrong()` mounts, Next is visibly
  disabled (dimmed, and a faint fill crosses it once; dimmed only under `prefers-reduced-motion`), and
  no click, Enter, Space or call to the returned `advance()` moves on. Jon's ruling of 29 Sep 2026: the
  explanation is on screen for at least that long, platform-wide (probability-pioneer's own 5s floor
  predates it and is its own). The floor is separate from a test's `fallbackMs`, which runs on its
  own clock.
- **Advance once.** `onAdvance` runs at most once per `wrong()` call, however it is triggered: a click,
  Enter or Space on the focused control, a game's own key handler calling the returned `advance()`, or
  a test's `fallbackMs`. A game that handles Enter itself routes it through `advance()`.
- **`clear()` cancels.** Removing a control cancels its floor timer (and a test's fallback) and its listener, so
  nothing it scheduled can fire after the game has moved on. A new `wrong()` on the same mount clears
  the old one first. (Found in phone-fit batch 1: the old `clear()` left the fallback running, so a game
  that advanced on Enter could skip a question 20 seconds later.)
- **A 44px target.** The control is at least 44px tall and wide.

**Why.** Advance delays had been tuned per game by guesswork: 800ms to 2400ms across 25 games, and
not one distinguished a right answer from a wrong one. No single number fits every reading speed —
too short and a slower reader never learns why they were wrong, too long and a quicker one is held
against their will. The fix is to stop picking a number.

**Rulings on feedback and replay (Jon, 8-9 Oct 2026; contract RULINGS-9OCT):**

- **Feedback on a wrong answer is shown, not skipped** (Jon, 8 Oct). A pause that holds the feedback on
  screen before the student can move on is allowed, and is the game's own: wrong-on-the-internet keeps its
  3 s pause before Try again (9 Oct). Do not shorten or remove it to speed play up.
- **Play Again may replay the mode just played, in the page** (complex-converter, 9 Oct), provided the
  game's mode menu is still one tap away from the end screen (complex-converter's end screen has Menu
  beside Play Again). A game whose end screen offers only Play Again adds a "Choose mode" control there.

**Rulings on skipping, logging and displayed numbers (Jon, 8-9 Oct 2026; recorded by contract DOCS-9OCT):**

- **Skip shows the answer and waits on Next** (Jon, 9 Oct, graph-transformer: "the learning needs to be shown not
  skipped"). A question's Skip, Give up or Reveal control shows the answer (and the working, where the game has
  it), then waits on Next; it never jumps straight to the next question. It holds for every such control, not one
  game's fix. (The initials overlay's Skip, which skips a leaderboard entry, is not a question control.)
- **A multi-part item logs one `question_answered` row per answer, not per question** (Jon, 8 Oct, Screening Room
  t4-017). Its gut check and its worked figure are two answers, and logging both shows where a student goes wrong. An
  analysis that counts questions groups by `question_index`; do not merge the rows in the game.
- **Number formatting is display-only; marking reads the stored value** (Unit Converter, UC-FIX, 8 Oct). Thousands
  separators (a comma for every number of 1,000 or more) go in prompts, options, keys and worked solutions as text;
  `dataset.val` and every value marking compares stay as the game stores them. A change that would alter what is
  marked right is a STOP, not a formatting fix.
- **"≈" for a rounded conversion factor, "=" only for an exact definition** (Jon, 9 Oct, Unit Converter t4-007:
  "1 mile ≈ 1609 m"; "1 inch = 2.54 cm" is exact). A verifier fails "=" before a stated conversion that is not
  the exact definition.

### 7.6.0 Answer once — MaffsLock (7 Oct 2026, contract F1)

**Every game marks through MaffsLock; no local answered flags.** `schools/assets/answer-lock.js`
(`MaffsLock`, loaded with `next-control.js`) is the one guard on input. The audits found the same faults
in 30+ games (register class 1): an option "locked" by a CSS class only, so Enter or Space still fired it;
a double-click on Next whose second click answered the next question; Check live during the pause;
stale timers that fired after the student moved on (two games finished and submitted twice).

- **`if (!MaffsLock.lock(container)) return;` first in every answer handler.** The first call for a
  question disables every answer control in the container (`disabled` and `aria-disabled`) and drops any
  later click, key or touch on them before the game's listeners see it; a second call returns false.
- **`MaffsLock.fresh(container)` when a question or screen renders:** all input on it is ignored for
  `FRESH_MS` (300ms), so the second click of a double-click, a second Enter or a double-tap lands on
  nothing. `MaffsLock.screen(container)` is a screen change: timers cleared, then fresh.
- **Every screen change goes through `MaffsLock.screen()`** (contract PLAY-AGAIN-SCREEN, 9 Oct 2026): a
  game's `show(id)` ends with `MaffsLock.screen(<the screen shown>)`, so Play Again, back to menu, mode select
  and results all open the fresh window on the new screen. A bare screen change put the menu under the
  pointer at once, and a double-click's second click took the student to `/leaderboards/`.
  `check-answer-lock.py` double-clicks Play Again in every migrated game: the second click must leave the
  page where it is and land on nothing the new screen has not covered.
- **Every per-question and per-screen timer is `MaffsLock.timer(fn, ms)`.** `MaffsNext`'s advance and
  `screen()` clear them all, so a stale timer can never fire.
- **The end-of-game handler is `MaffsLock.finishOnce(fn)`**: `game_completed` and `submitScore` run at
  most once per session; `MaffsLock.newSession()` starts the next run.
- A control MaffsNext mounts, or anything inside `data-maffs-lock-skip`, is never locked.
- Checked by `scripts/test-answer-lock.py` (the asset, with planted faults) and
  `scripts/check-answer-lock.py` (every migrated game played in Chromium; `NOT_YET` may only shrink).
  In CI it is seven lines (contract ANSWER-LOCK-STATIC, Jon, 22 Oct 2026): "Answer lock, static rules and
  self-test" (`--selftest && --static`: the static rules, `NOT_YET` and the cloud list, reported once, no game
  played) and "Answer lock in play, part 1" to "part 6" (`--part i/6`: every sixth migrated game in slug order,
  games only). Until then part 1 also ran the self-test and the static rules, so it was always the heaviest
  part (median 299 s against 147-224 s) and, once How Many Parts? joined the migrated games, over the per-line
  limit for every PR touching a migrated game. The self-test proves each game is played by exactly one part,
  the static report runs on exactly one line, and a static fault still fails.
- **Adopting MaffsLock includes the game's lock-hint declaration; the game passes `check-answer-lock.py`**
  (contract LH, 7 Oct 2026). The declaration says how the check produces a wrong answer. It is the game's
  own fact, so it lives in the game's page, never in the shared script: one HTML comment,
  `<!-- maffs-lock-hint ...` then a JSON object, then `-->`. Its keys are `answer` (JS that submits an
  answer, given `i`; it may return a promise), `ready`, `start`, `start_sel`, `level`, `surface`, `keys`,
  `each`, `mark_any` and `repeat` (check-answer-lock.py's `HINT_KEYS` documents each). A JS value may be a
  list of strings, joined with nothing between them. `{}` declares a game the generic driver plays unaided.
- **The check is deterministic: a verdict never depends on a draw or on timing** (contract DET, 8 Oct 2026).
  Every page's `Math.random` is seeded (`--seed`, default 1, printed in the check's first line), so a seed
  plays the same questions and gives the same event log every run. The driver never waits a fixed time on
  the path to a wrong answer: it taps only when no fresh window is open (`MaffsLock.isFresh()`, read-only),
  takes the next question as up only once it has rendered (a new `fresh()` call, or an enabled option
  group) and its window is over, and a tap the page sees land in a window is made again once it closes.
  A failure is fixed in the driver or the declaration, never with a retry. **A two-option game declares an
  `answer` that picks the option differing from its own key** for attempts `i >= 1` (the wrong answer then
  comes first time on every draw); for `i = 0` (the tap-through) it presses the first option, as the
  generic driver does. prime-or-composite, fraction-equivalence and factor-race are the pattern.
- **Script order is free.** answer-lock.js and next-control.js do not read each other at load (MaffsNext
  asks for `window.MaffsLock` only when it advances), so either may load first.
- **The home lane adds a game to `MIGRATED`.** A game the cloud lane migrates is judged in full as soon
  as its page loads the lock. Its failures are reported, not failed, only while it is on the
  `cloud-remaining` list in `scripts/answer-lock-state.json`. Once the cloud lane takes it off that list, a
  failure fails CI.

### 7.6.1 The phone rule — the reason and the control both above the fold

Added 30 Sep 2026 (Jon's contract; first built in `six-sevens-bruv`).

**On a narrow screen, hide the controls that cannot be used during the feedback, and collapse the
secondary panels, so the reason to read and the `Next →` control both sit above the fold.** A
student who has to scroll to find Next either never reads the reason (they hunt for the button) or
never finds the button. Measure against the viewport minus the site footer, which is fixed and
40px tall.

Fit is measured in page coordinates (rect + scrollY), as measure-phone-fit.py does: MaffsNext's reveal makes Next reachable but does not count as fitting.

- **Hide what cannot be used.** An answer keypad is locked while the feedback shows, so it is
  hidden, and the feedback takes its space. On a **wrong** answer only: a right answer shows one
  line for a moment, and hiding the keypad then makes it vanish and return under the student's
  thumb on every right answer.
- **Collapse secondary panels** on screens 600px wide or narrower. A progress picture (Six
  Sevens' 12 × 12 grid) becomes a one-line bar ("13 / 78 gold") that opens on tap, with
  `aria-expanded`, and at least 44px tall. The end-of-session screen still shows it in full.
- **Order: the fact → the hint → the picture → Next.** The reason to read always comes before the
  control.
- **Shrink a picture without changing what it says.** Smaller dots on a narrow screen, but every
  dot drawn (see "Scaffolds fade" in §12: a count is never scaled).
- **When the picture still cannot fit on a short screen (600px tall or less), it moves below Next.**
  This is a fixed CSS rule, not a per-question measurement, so the same phone always gets the same
  layout. It changes the visual order only; the reading order stays fact, hint, picture, Next.
  **The hint never moves below Next.**
- **Keep the title and the Aa toggle on one line during play** on narrow screens, rather than
  wrapping the toggle under the title.
- **Never shrink a tap target below 44px** to make room.

**When the asking screen may scroll (Jon, 1 Oct 2026).** Only when the content needed to answer cannot
fit: when the question itself (Better Value's scenario, two deals and four conclusions; Expected Damage's
two track cards on its longest questions) is taller than the screen at a legible size. The feedback screen
must always fit: the reason and Next above the fold, by folding away what cannot be used and, on a short
screen, moving a picture below Next. Record each game that takes this exception in todo §3.9.

**How it is checked.** Measure the wrong-answer screen at 320 × 568, 375 × 667 and 390 × 844, for
every question shape the game can produce, not a sample: Six Sevens was measured on all 144
orientations of its facts. Record where Next lands, confirm there is no horizontal scroll at 320px,
and confirm the on-screen order. Free Daily Pizza, whose pictures also sit behind `MaffsNext`, is
built to this rule and measured on all 518 items at all three sizes by `scripts/verify-free-daily-pizza.py`
(30 Sep 2026). There the stage label hides during the feedback and pictures shrink, but a fraction is
never shrunk: Jon's ruling, every fraction on screen stacked and big enough to read, never 1/3.
Typed fractions use MaffsFractionInput (schools/assets/fraction-input.js); check-fraction-input.py enforces it.
A page using MaffsFractionInput turns Check on, and lets Enter mark, only when the input's filled() is true; never from raw(). (KEYPAD-BOXES-PAGES, 4 Dec 2026.)

**Known gap (30 Sep 2026): the Aa (OpenDyslexic) mode.** Its wider spacing and double line height
make the hint much taller, so in Six Sevens Next still lands below the fold at 320 × 568 and
375 × 667 with Aa on. That is much better than before (1,077–1,268px down the page before,
595–850px after) but not fixed. **Ruled 1 Oct 2026 (Jon): fixed once, in its own contract, across `six-sevens-bruv`, `free-daily-pizza`
and `new-shapes`** (New Shapes' parallelogram asking screen is 11px over at 320 × 568 in Aa; Free Daily
Pizza is not yet measured in Aa). **Built 10 Dec 2026 (contract AA-PHONE-FOLD): fold.css's phone fold
(`.maffs-fb-pic`, `.maffs-spare` in `.maffs-fb-open`, `.maffs-fb-more`) gives Aa on a phone the short screen's fold; It's
Just Base 60, Bruv adopted it first, and the other games adopt it one per contract (todo AA-PHONE-FOLD-ADOPT).**

**The gate: every answer option above the fold (26 Oct 2026, Jon's ruling; contract LOOK-REDS-2).**

- **Asking screen.** In normal mode at 320 × 568, 375 × 667 and 390 × 844, and in Aa mode at 375 × 667 and
  390 × 844, the **last** answer option ends above the fold. A rule that only asks that the options *start*
  above the fold passes a question whose last option is hidden, so a student can be choosing from three of
  four options without knowing it.
- **The Aa exception: Aa mode at 320 × 568.** There content may scroll: the answer options must **start**
  above the fold, and nothing may be clipped; an overflow beyond that is a warning, not a failure.
  OpenDyslexic at 320 px cannot fit a four- or five-line GCSE prompt and its feedback on one screen, and
  shortening the wording would weaken the feedback for every student. **First logged instance:** Distinctly
  Average GCSE, 114 items over at 320 × 568 in Aa (worst 184px), measured 26 Oct 2026; after its layout pass,
  the options start above the fold on every item, the last option ends below it on 12 GCSE items (worst 55px), and Next is below it on 145 items: 92 GCSE items that are not about the median (worst 174px) and 53 median items (16 Foundation, worst 33px; 37 GCSE), where the collapsed card (§7.6.2) is too wide in OpenDyslexic to sit beside Next and wraps above it.
- **The Core Maths papers' exception (Jon, 20 Nov 2026; contract CORE-PAPERS-NO-LETTERS, Amendment 2).** The Core Maths papers (core-maths-paper1, -2a, -2b, -2c) carry exam-length items and may scroll at every size (Jon, 20 Nov 2026). Still required: no sideways scroll, and Next reachable after a wrong answer. They sit on the `scroll-exempt` list in `scripts/phone-fit-state.json`: `measure-phone-fit.py` measures and reports them, never fails them on the fold and never flags them stale; and `scripts/core_paper_deal.py` prints every question's fit at the six phone sizes as a report (on 19 Nov 2026, 121 of the 144 questions ended past the fold somewhere, worst 704px in Aa at 375 × 667; no spacing above the options could close it).
- **Feedback screen.** After a wrong answer, Next is above the fold at all three sizes in both modes, with
  Aa at 320 × 568 the recorded exception. This is the paragraph "When the asking screen may scroll" above,
  restated for Aa.
- **How it is checked.** `scripts/measure-phone-fit.py` (and `--aa`, and `--laptop` at 1366 × 768 and
  1280 × 720) measures every roster game's first question at its default level. Three rules fail the run
  (exit 1). The asking-screen rule fails it in every mode. Sideways scroll, on the asking screen or after a wrong
  answer, fails it in every mode, except at the entries on the shrink-only `sideways` list in
  `scripts/phone-fit-state.json`. Next below the fold after a wrong answer fails it on a laptop (ruling R2). On a
  phone, Next below the fold is reported, not gated, because a generic driver sees one question and a game's own
  all-items measurement is the proof (Distinctly Average's: every item, every wrong option, three sizes, both
  modes). On a laptop, a game with a start picture (§7.5.4) fails the entry `1280x720 start` only when the picture pushes Start
  below the fold: Start is measured as served and with the picture hidden, and it fails when it ends above the fold
  without the picture and below it with it (Jon, 12 Dec 2026). Below the fold either way is a tall start screen, reported
  and never judged (todo SLIM-START); on a phone the start screen is reported only. CI runs it through `.github/workflows/phone-fit-full.yml` ("The full run", below).
- **Two lists that only shrink** (the `check-theme.py` and answer-lock pattern), in
  `scripts/phone-fit-state.json`, per mode. **`known-failures`**: each game already failing the gate, with
  the sizes at which it fails; reported, never failed. **`unmeasurable`**: the games the driver cannot
  measure (it cannot reach their asking screen), so they never read as passing. A gate failure that
  is not on the list, a listed size that now passes, a listed unmeasurable game that now measures, and an
  unmeasurable game not on its list each fail the run. A game comes off a list in the PR that fixes it; a
  game is never added. **First recorded 26 Oct 2026:** 45 roster games on `known-failures` (44 live, and
  `glorious-gantt`, unlisted; 39 in normal mode, 44 in Aa) and 14 on `unmeasurable`, in both modes; the
  per-game sizes are in the file and in `docs/audits/phone-fit-gate-2026-10-26.md`. A game that took the
  1 Oct exception for a question taller than the screen (todo §3.9) and fails the gate is on the list:
  Better Value is.
- **A declared non-answer region (6 Nov 2026, contract PHONE-FIT-ASIDE).** A container holding controls that are not
  part of answering the question (a leaderboard's name box and Submit Score) carries `data-mfg-aside="<what>"`, and
  `scripts/measure-phone-fit.py` neither counts nor presses anything inside it. It may never contain any part of the
  question's answer controls: an option group found inside one fails the run, whatever the lists say.

**The full run.** `.github/workflows/phone-fit-full.yml` runs `scripts/measure-phone-fit.py` in every mode (normal, Aa,
laptop) on three triggers (#875, PHONE-FIT-CHANGED-GAMES, 22 Nov 2026). Every pull request: every live game if it changes
a shared path (`scripts/ci-deps.py` `is_shared()`, the workflow itself included), else only the games whose own files it
changes (`measured_pages()`, `--only`), else nothing; its result shows on the PR, and `scripts/merge-pr.py` refuses a red
one. A push to main: the same rule. Nightly and manual runs: every live game.
A red full run on main is fixed before new game work.

### 7.6.2 The reference card — the house pattern for help and reference panels (26 Oct 2026, Jon's ruling)

A rule, method or reference a student may want while answering (Distinctly Average's "Finding the median")
is a **reference card**: the shared `.maffs-ref` in `schools/assets/fold.css`, one native `<details>`, so it
needs no script, opens from the keyboard and is read once by a screen reader. A help panel that sits open
above a question pushes the options down the screen, which is the likeliest shared cause of the games on the
known-failures list (§7.6.1).

- **Asking screen: collapsed**, as one 44px "Show the rule" button **below the options**, so it never pushes
  them down. Opening it is the student's choice.
- **Feedback, after a wrong answer: between the working and Next**, never below Next (§7.6.1: the hint never
  moves below Next). **Open where it fits; collapsed on a phone where it would push Next below the fold.**
  CSS cannot open a `<details>`, so the feedback carries two copies, `.maffs-ref-fits` (open) and
  `.maffs-ref-phone` (collapsed), and the game's own media query on viewport height swaps them, within a
  width band, because the card's height depends on the width. The thresholds come from measuring every
  item; no script decides. `.maffs-ref-row` holds the copies and the Next mount: collapsed, the card sits
  beside Next on one line and costs no height; opened by the student, it takes the full width above Next.
  A worked solution after a wrong answer is a reference card too: above Next, open where it fits, collapsed
  wherever it would push Next below the fold, the 1280 x 720 laptop included (Jon, 19 Nov 2026).
- **A game tints it** with two non-base tokens, `--ref-bg` and `--ref-edge`, and styles only its content;
  everything else is in `fold.css`. Every rule is scoped to `.maffs-ref`, so a page without one is unchanged.
- **Not a fading scaffold.** "Scaffolds fade" (§12) withdraws an open aid once the student can work without
  it. A reference card is never open on the asking screen, so it has nothing to fade: Distinctly Average's
  open-until-two-right streak was removed when its card moved onto this pattern.
- **Distinctly Average, measured 26 Oct 2026** (all 136 median items open in the feedback): Next needs a
  viewport 922px tall at 320 wide, 839 at 360, 817 at 375 and 777 from 390 to 480 in normal mode; 978 to
  1,178 in Aa; 1,289 (Aa 1,715) from 481 to 600, where the phone compaction stops. So it opens at
  390 × 844 in normal mode, and is collapsed at every other canon size. Wider than 600px it is open:
  §7.6.1 governs the narrow screen. On a 1280 × 720 laptop a median item's Next sits at 931px against a
  680px fold even without the card (outside this rule; recorded, not fixed).

### 7.6.3 Screen readers and keyboards (SCREEN-READER, Jon, 18 Dec 2026; the check, 24 Dec 2026)
Visually impaired students use their own screen readers (VoiceOver, TalkBack, NVDA, JAWS); the site works with them and adds no voice of its own. Every game page has: **(a)** a polite live region (`aria-live="polite"`, or `role="status"`) that receives the marking feedback ("Correct", "Not quite" and the reason); a page that must have a line read again loads `schools/assets/announce.js` and calls `MaffsSay(text)` (one hidden `role="status"` region, made when the page is ready, at once if the document has loaded and else on DOMContentLoaded, so it is on the page before its first text changes; the check counts a page that loads it and calls it as passing (a), and fails one that calls it without loading it, or loads it and never calls it); **(b)** a name on every button and input (text, `aria-label`, `aria-labelledby`, `title`, or a `<label>`; a placeholder is not a name); **(c)** every answer control reachable and usable from the keyboard (a real `<button>` or `<input>`, or a `role` and `tabindex` with Enter and Space handled); **(d)** KaTeX left on its default output, so its MathML is present (never `output:'html'`). `scripts/check-screen-reader.py` (CI) reads (a) to (d) from each game page, with the warn-first list `scripts/screen-reader-warn.json` (shrink-only, canon 7.8.4); it is a static read, so a passing page still gets the occasional listening test. The fix batches (5-8 games a PR, easiest first) remove each page from the list and fix a shared shape in its shared asset, once. No spoken audio is added, no visual change except missing focus outlines, and the maths is never simplified.

## 7.5 Theme

**Every game takes one register (Jon's ruling, 2 Oct 2026).** It replaces the three-row table
(portal; light/playful Nunito + Press Start 2P for KS3; dark for GCSE+) and the lowest-tier rule
that chose between them.

**Why.** The priority audience (§0) is students working at grades 1–3, and post-16 resitters above
all. The old table assumed the youngest person in the room is the one the content is pitched at.
For these students that is false by design: the maths is basic because they missed it, not
because they are young, and a 17-year-old handed a pastel, pixel-font times-tables game has been
told what the site thinks of them before the first question. A Year 7 loses nothing by being
spoken to as an adult; a resitter loses a great deal by being spoken to as a child. **The fun
comes from the mechanic, not the font.** The reference is Oak National Academy: calm, credible,
the same look whatever the age. This reasoning was first ruled for the resit strand alone (30 Sep
2026, `six-sevens-bruv` the first game under it); this ruling makes it the rule for every game.

**The register.**

- **Fonts: Outfit for text, JetBrains Mono for numbers and code.** No other font family, except
  OpenDyslexic in Aa mode, which wins over both.
- **No emoji in the game header** (`<h1>`).
- **Student-facing copy is age-neutral**: no year group, no key stage, no "primary" or "secondary
  school", no "when your teacher introduces this". A level's *name* on a button may still be a
  qualification (GCSE, A-Level, Core Maths); a key stage or a year group is replaced by what the
  level does (Split It's KS3 button reads "Foundation", Jon's ruling of 2 Oct 2026; a third level, if a game has one, is "Advanced"; a Year 6 level is "Starter", SR-11). **Level keys never change**: the Firebase leaderboard keys (`ks3`, `gcse` …) stay as they are, and the label a student sees is declared once per game and read by the leaderboard hub too (§3.12; it folds into `games.json` when that is built).
- **Each game keeps its own `--accent`** (and `--accent-dim`). The level colours of §3.1 are portal
  chrome and are not a game's accent. A game's own colours are deepened within their hue until they
  pass on cream (text 4.5:1, meaningful graphics 3:1), as tasks NEW-LOOK-C1b, C1c and D1 to D3 did;
  a game's accent is its own to measure, and a colour changes only with its contrast re-measured.
- **One palette, cream, for every game (Jon's ruling, 11 Dec 2026), set by the rule below**, never
  chosen per game.

**The palette rule.** Every game takes `data-theme="light"`, the cream palette of `theme.css`
(Jon's ruling, 11 Dec 2026, 09:44, "yes change the rule", reversing his ruling of 2 Oct 2026, which
had A-Level, A-Level Year 2, Further, Core, L3 and L4 games dark; the dark palette is retired, contract
NEW-LOOK-C1b). The value is **derived from the Levels column of `docs/rules/game-roster.md`**,
never chosen and never set by editing the roster: the only copy of the rule is `palette()` in
`scripts/check-theme.py`, which gives light for every level the roster uses, and a level label it does
not know fails CI rather than taking a default.

Games for Year 6 and below give their main objects a character: faces, reactions and a look of their own (Some Thingies is the model).

**Child look: one shared fragment rule (MaffsKids); the class page /class/#<Name> lists every game with a child look** (Jon, 21 Nov 2026; contract CLASS-PAGE). `#kids` is the child look and `#kids/<Name>` greets the class; the rule (decoded, trimmed, 1 to 20 letters, spaces, hyphens or apostrophes, at least one letter; no second "Class") is `schools/assets/kids-look.js`, used by every child-look game, the class page and site-nav.js, and held by `scripts/test-kids-look.py`. The class page lists the games marked `"kids": true` in `data/games.json` (written in by `scripts/apply-class-page.py`; data/ is never published) and passes `#kids/<Name>` to each; a game opened from it goes back to `/class/#<Name>` (§7.5.8). The class name lives only in the link: never in the repo (check-site.py's site-wide part holds any names in `MAFFS_CLASS_NAMES` to comments only and refuses a hard-coded class link; the documented example, Example, is invented and not held: CLASS-NAME-SCRUB, Jon, 26 Nov 2026), never sent, never stored. The page is noindex and in no menu, search index or sitemap.

**Two stylesheets: `schools/assets/site.css` for the front pages, `schools/assets/theme.css` for
games.** The front pages (portal, hubs, teacher and parent pages, feedback and the rest: contract
NEW-LOOK, tasks A, B1 and B2) share `site.css`. Its tokens are `--paper` `#fff7e3`, `--white`
`#fffdfa`, `--cream` `#f3ead2`, `--ink` `#211c19`, `--muted` `#5e5347`, `--line` `#bcae91`,
`--line-strong` `#8f7b55`, `--yellow` `#ffd43b`, `--tomato` `#ef5843`, `--teal` `#075c56` and the level
colours of §3.1; its header holds the measured contrast table. `theme.css` holds the games' base
tokens, the one cream palette (on `data-theme="light"` on `<html>`) and the font stacks, and loads both
fonts itself. Games load `theme.css` and never `site.css`, so the look changes in one place for every
game. Base tokens, which a game never redefines: `--bg`, `--surface`, `--surface-alt`, `--text`,
`--muted`, `--border`, `--correct`, `--wrong`, `--hint`, `--font-text`, `--font-num`. A game sets
`--accent`, `--accent-dim` and any non-base tokens of its own (Split It's three ratio-bar part
colours), all in its `:root`; a colour hard-coded anywhere else becomes a token. Write every font as
`var(--font-text)` or `var(--font-num)`: in Aa mode `theme.css` switches both tokens to
OpenDyslexic, so every element follows (before, any element with its own `font-family`, such as
Split It's pixel-font score, stayed out of Aa mode). Aa mode keeps the per-game snippet's
reduced-glare background, now a token: cream `#fdf6e3`. `theme.css` coexists with `opendyslexic.css`
(font faces only) and `site-footer.css` (its own colours, no font) and edits neither.

**Contrast, measured 11 Dec 2026** (contract NEW-LOOK-C1; relative luminance, WCAG 2 formula; AA is
4.5:1 for text and 3:1 for the border that identifies a control). Copied from `theme.css`'s header,
which is the source: change a token only with its table re-measured there and here.

| Cream | on `--bg` `#fff7e3` | on `--surface` `#fffdfa` | on `--surface-alt` `#f3ead2` |
|---|---|---|---|
| `--text` `#211c19` | 15.80 | 16.62 | 14.07 |
| `--muted` `#5e5347` | 7.01 | 7.38 | 6.24 |
| `--correct` `#166534` | 6.68 | 7.02 | 5.95 |
| `--wrong` `#b91c1c` | 6.06 | 6.37 | 5.39 |
| `--hint` `#a14a05` | 5.62 | 5.91 | 5.01 |
| `--border` `#8f7b55` (control border, not text) | 3.83 | 4.03 | n/a |

### 7.5.1 How it is checked, and how a game moves onto it

`scripts/check-theme.py` runs in CI (Tiers 1 + 2 job). Every roster game is in one of two lists in
the script. **MIGRATED**: every rule is enforced and a breach fails CI — links `theme.css` once in
`<head>`; `<html>` carries the `data-theme` the rule gives; no `font-family` outside the stacks and no
Google Fonts link of its own; no base token redefined in the game's CSS or script; no hex colour
literal outside `:root`; no emoji in `<h1>`. **NOT_YET**: the same findings and the game's expected
palette are reported and never fail. It also reports, for Jon to rule on, the age-specific wording in
each NOT_YET game's static page text (its start screen; text a script builds is not read).

**The NOT_YET games keep their own look until each is migrated** (the new-look switch-over, 11 Dec
2026, PR #1034): the games that have not moved onto `theme.css` keep the page they have, in the order
of answers played (to-do NEW-LOOK-REST). When this was written, **70 games were left on `new-look`
NOT_YET and 49 were MIGRATED**; the lists are `NOT_YET` and `MIGRATED` in `scripts/check-theme.py`,
which is the count's only source.

**Migration is per game, never by sweep.** Two site-wide sweeps once left `chart-interrogator` and
`modular-battle` dead for six months. A game moves from NOT_YET to MIGRATED in the PR that migrates
it, with its phone fit re-measured (§7.6.1) in normal and Aa mode (`measure-phone-fit.py --aa`) and
its wording changes quoted for Jon. The order is in to-do §3.12: the resit suite (the audit's candidate list, `docs/resit-coverage-audit.md` §10.5; not the two-game resit strand, to-do §3.13) first, each
game's migration and its phone-fit fix done together, three at a time. **A new game is built to the
theme and goes straight into MIGRATED.** If a game can only look right by redefining a base token,
the token set is wrong: report it, never add an exception.

**Why this section was rewritten.** The old rows needed a tie-break (the lowest-tier rule, added 22
Sep 2026 after `suvat`, `trig-worms` and `modular-battle` were found in KS3 styling while serving no
KS3 tier), then an exception (the resit strand, 30 Sep 2026), and still drifted: the 30 Sep resit
audit (`docs/resit-coverage-audit.md` §5) found 12 games rendering a different row from the one canon
gave them, six still rendered pixel or rounded fonts, and colour names differed from game to game
(`--accent` and `--primary`, `--correct` and `--green`). Every game styled itself from scratch and
nothing was checked, the footer's failure before §7.5.2. One register, one stylesheet, one derived
palette and one check replace the rows, the tie-break and the exception.

### 7.5.2 The site footer — one markup, one stylesheet, checked in CI

Added 2 Oct 2026 (to-do §1.28). Every page carries the same footer: a fixed ink (`#211c19`) bar
with paper (`#fff7e3`) links, exactly 40px, one line. Its look lives only in `schools/assets/site-footer.css`; its markup, ten
root-absolute links (About · Leaderboards · Spec Map · Parent guides · What's changed · Ugh, stats ·
Printable packs · Contact · Privacy · Feedback), lives only in `scripts/check-footer.py` as `CANONICAL`.
`scripts/apply-footer.py` writes both into every page (idempotent); `check-footer.py` fails CI on a
page without the footer, a footer that differs by a byte, a missing stylesheet link, or any
`.site-footer` rule outside the shared stylesheet. Exempt pages, each with its reason, are listed
in `check-footer.py` (escape rooms and their teacher pages, redirect stubs).

**Below 810px only About · Contact · Privacy · Feedback show on the same 40px line** (Jon, 15 Nov
2026): `justify-content: safe center` centres them when they fit and start-aligns them when they do
not, so none is lost off the left edge; a CSS-only shading cue sits on whichever edge has more;
every link is a 40px-high tap target. **The bar
stays exactly 40px**: every game's phone fit (§7.6.1) measures its fold as the viewport minus it.

**No footer links during a run (Jon's ruling, 27 Oct 2026).** Footer links sit where the thumb lands mid-game: pinned, beside Next (Jon mis-tapped Spec Map); in the flow, they rise into the spot the finger just left when the page shortens (the answer-lock double-tap on Next, planted A/B on proportion-blaster: with the footer in flow its second tap navigated away). The fix is state-based, not a timing guard (a 700 ms inert window was rejected). **Shipped for The 6 P's only:** it shows the footer on the start and results screens and removes it (display none: out of the tab order, not hit-testable) on a question, its feedback and between topics, driven by its own `show()`; the header links stay as the way out; `verify-the-6-ps.py` checks every state, with two plants. **Every other playable page keeps the pinned footer.** **Deferred to after the infrastructure freeze (Mon 2 Nov): the site-wide state-based fix** (a shared script that removes the footer while a run is in progress, for every page under games/, escape-rooms/ and the-6-ps/, and a check). The in-flow variant (`site-footer--flow`) was tried and dropped.

**Never hand-copy the footer or its CSS into a page.** It was copied by hand into 125 pages until
October 2026; the copies drifted into four link sets, and all of them shared one defect (on a phone
the links ran off both edges and could not be reached). To change it, edit `CANONICAL` or the
stylesheet, run `apply-footer.py`, then `check-footer.py`. A new page needs only
`<footer class="site-footer"></footer>` before `</body>`; a page gaining the bar for the first
time needs `padding-bottom: 40px` (or equivalent) so the bar covers nothing.

**Never hand-copy the top bar or its CSS into a page** (contract LEADERBOARD-PAGE, Jon 27 Nov 2026). Every
site page that is not a game or an escape room carries one page bar, first in `<body>`: the MaffsGames name
home, an optional link up to its section (the parents' guides, "When will I use this?"), "← Back to Games" as
an `a.back-link` (site-nav.js sends it to the hub the page was opened from) and the Aa button where the page
has one; 48 px, in the flow, styled only by `schools/assets/page-bar.css`. Its markup lives in
`scripts/check-page-bar.py` (`bar_for()`, the sections, the opt-outs: the portal, which is home, and test
fixtures), which holds every page to it in CI; `scripts/apply-page-bar.py` writes it, and
`scripts/build-uses.py` writes it into the pages it generates. Until then eight hand-copied variants of
`nav.nav` existed, and five pages (the leaderboard hub among them) had no way home at the top at all. Games
are not on it: their bar is the SITE-BAR pilot's.

### 7.5.3 Name the maths, never the student (Jon, 7 Oct 2026; contracts ESSENTIALS and ESSENTIALS-WORDING, 8 Oct)

**Student surfaces describe the maths, its difficulty and learning goals, never students by attainment or ability; only teacher surfaces may say resit or post-16.** A link
posted in Google Classroom or Teams shows its page's description and og/twitter tags to the whole class. Until
8 Oct 2026 the two rooms built for a resit class opened "A GCSE resit escape room on...", and the portal's
cards said "for a GCSE resit class". Until the same evening /essentials/ was a teacher surface and /updates/ was
never scanned, so both still said "resit" ("resit page", "resit students", a link to /resit/).
**Jon, 8 Oct 2026: the section is "Essentials" everywhere public; no public page labels a student as a resitter.**

**Jon, 30 Oct 2026:** attainment and ability labels on students (for example, "students working at grades 1–3",
"low-ability learners" or "bottom sets") are prohibited. Grade bands describing a room's or game's difficulty or
level are permitted, including KS3 escape-room metadata ("A 15-minute maths escape room for grades 1 to 3.").
Learning goals such as "working towards grade 4" and "aiming for grade 4" are permitted.

- **Student surfaces:** every game and escape-room page, including its description, og and twitter tags; the
  portal and /escape-rooms/ cards; /essentials/ and its metadata; /updates/. They say, e.g., "A GCSE escape
  room on factors, primes and HCF".
- **Teacher surfaces:** each room's teacher.html, and the teacher and parent guides, only. They may say resit
  or post-16.
- **Checked by `scripts/check-student-labels.py`** (CI, site-wide checks): "resit", "retake" or "post-16" in a
  student surface's visible text, shown attributes, script strings or description/og/twitter tags fails; the same
  channels reject attainment and ability labels on students. Code comments and docs
  are exempt. A page whose label is maths content rather than a label on the player is in its `KNOWN`, with
  the reason: reported, never failed, and stale once the label is gone (given-that's tree-diagram question
  about students re-sitting, 8 Oct 2026, awaiting Jon's view).
- **/essentials/** (until 8 Oct 2026 /resit/, which now redirects there, as /schools/spec-map/ does) is headed
  "Essentials", with the teacher line "GCSE Foundation maths for students working towards grade 4, in school or
  college."
- **A site fact is never hand-typed beside its data.** The homepage title and description carry no game or
  room count (each was stale within a week: "96 games" while the portal listed 91); the range reads "KS3 to
  Further Maths" everywhere on the homepage. **Canon, CLAUDE.md and AGENTS.md follow the same rule** (Jon, 5 Nov
  2026, contract CANON-LIVE-COUNTS): they point to the list a figure comes from (the roster, `data/games.json`,
  §11.1 and the hub) and type no live count of games or rooms; a dated line of history keeps its figures. Canon's
  "Thirteen rooms live" stood beside a hub of 14, and its "101 games live" beside its own "99 live games".
  §11.1's live rooms are held equal to the hub by `scripts/check-canon-rooms.py` (in CI).

### 7.5.4 The start-screen mount: the one place for start-screen notes (Jon, 23 Oct 2026; contract START-MOUNT)

Every game with a start screen carries `<div class="maffs-start-note" data-maffs-start-note></div>` once, as the last
child of its start container (below the Start control and any level or mode picker). **A site-wide start-screen note
mounts there and nowhere else**: it needs no per-game code and no loader that guesses a game's ids (the start containers
are `#startScreen`, `#menu`, `#menuScreen` and five others). The mount is empty and takes no space until a script fills it.
It is shown before play and hidden once play begins, because its container is.

`scripts/check-start-mount.py` (CI, site-wide checks) holds the container each game uses (`CONTAINERS`) and fails if a live
game is in neither that table nor `NO_START`, has no mount or two, has the mount outside its recorded container, shows it
too late (not visible before Start) or too long (still visible once play has begun; each game is played to its first
question in Chromium). `NO_START` lists the games that open straight into play (52dle, Equatle, Estimation Golf, Factor
Theorem); they carry no mount. A new game takes the mount and a `CONTAINERS` entry in its first PR. `teacher-invite.js` and
its mounts are separate (§7.1: the results screen) and are not touched by this.

A listed game without its own start art carries its cover immediately before its start-note mount, after its title, picker and Start control (Jon, 12 Dec 2026, 09:09: a cover above Start pushed Start below the fold), written by `scripts/apply-start-art.py` and held by its check. A phone cap or hide is a `data-start-art` in the script's `CAPS`, never the game's CSS (`CAPS` is empty since 12 Dec 2026: a cover below Start cannot push it). A game whose mount does not sit below its Start control is in the script's `PARKED` until its page has a start container that wraps both. On a laptop (1366 × 768, 1280 × 720) the picture must not push Start below the fold: `measure-phone-fit.py --laptop` measures Start twice on the start screen, as served and with the picture hidden (the selector comes from `apply-start-art.py`), and the entry `<size> start` fails only when Start is above the fold without the picture and below it with it. Below the fold either way is a tall start screen: listed in the report's "Tall start screens on a laptop" section, never judged, and owned by the todo row SLIM-START.

Start pictures are shown whole, never cropped, and shrink to fit the existing height caps (Jon, 1 Jan 2027).

### 7.5.5 The answer count: "N questions answered since September" (Jon, 22-23 Oct 2026; contract ANSWER-COUNTS)

A figure on a page is a claim, so this one comes from one generated source and is never typed by hand (checked). The
counts Apps Script (`docs/apps-script-counts.js`, deployed by Jon, set up by `docs/apps-script-counts.md`) is a separate
project that reads the analytics Sheet through the Sheets advanced service with the read-only scope, counts `question_answered`
rows per `game_slug` since 1 September (Europe/London; the counts restart each 1 September), incrementally, and answers
`{as_of, since, total, games}`. `.github/workflows/answer-counts.yml` fetches it three times a day (cron `40 5,11,17 * * *`, UTC; Jon, 24 Oct 2026: GitHub started no scheduled run on the first morning, so there are three slots, and a run with unchanged figures commits nothing), `scripts/fetch-answer-counts.py`
validates it, and `schools/assets/answer-counts.json` is committed with `[skip ci]`; a failed run leaves the file as it was.
`.github/workflows/maffscards-daily.yml` (DAILY-DEAL, 25 Nov 2026) commits to main the same way, started by hand only: `scripts/set-maffscards-daily.py` validates Jon's result for MaffsCards' "Today's deal" and writes `games/maffscards/daily.json` (`docs/apps-script-creator.md`).
The same run publishes a second file, `schools/assets/ugh-stats.json`, for the "Ugh, stats" pages (contract UGH-STATS-DATA, 14 Nov 2026): the script's `?stats=1` answers `{as_of, daily, levels, hours, countries}` (games started per UK day, level and hour, and GA4 sessions by country; complete days only; every count from 1 to 9 published as `"<10"`), fetched, validated and committed on its own, so a fault in either file never stops the other; `docs/apps-script-counts.md`, "Stats", has what it counts.

**Every slug is counted; the total never falls (Jon, 27 Oct 2026).** The validator once rejected the whole file for a slug off the roster (`the-6-ps`, a page that sends events but is not in `games/`; every run from 10:56 UTC on 27 Oct failed). There is now no slug check: the file holds every slug the Sheet returns and the total is all rows. The rules left are whole numbers, total = sum of the per-slug counts, `as_of` today, and a new one: the total may not fall below the published file's total in the same school year (`since` equal), which fails the run with "the counts only grow, so rows have been lost". The selftest plants an unknown slug (counted) and a lower total (fails).

`schools/assets/answer-count.js` fills the start-screen mount (7.5.4) with that game's count from 1,000, and the
homepage's `[data-maffs-answer-total]` with the total from 10,000. It shows the daily file's figure at once. On a phone (600 px and under) the homepage's header links sit behind a Menu button (one short row) and the total sits directly under the trust line, above the search box; above 600 px the header and the total inside the search card are unchanged (HOME-PHONE-HEADER; Jon, 12 Dec 2026).
**A game page shows the daily file's figure only and never calls the live address** (Jon, 23 Oct 2026: both Apps Scripts
run as Jon and share one concurrent-execution limit, so a class opening games together could crowd out `doPost` and lose
events). Only the homepage fetches the live address: once on load, then every 60 s while the tab is visible, for 10 minutes
at most (a homepage left open in a classroom must not poll all day), counting up to a higher figure (never down; no
animation under `prefers-reduced-motion`). The address appears in no page and no script but the loader (checked, and a game
page requesting it fails in Chromium). A source whose `as_of` is more than 7 days old, or nothing loading, shows nothing;
so does a page with no mount. The published file is `schools/assets/answer-counts.json`, not `data/` (`data/` is excluded
from the site, canon 7.7).
A page with a mount loads the script once, deferred, after `analytics.js` (one line per page; `scripts/check-answer-count.py`).
Jon's own play on the live site is counted: nothing is filtered. The Sheet does not record the host, and `mfg()` was
gated to the live host only on 16 Sep 2026, so test events written between 1 and 16 Sep are in the count.

**The offset in `as_of` is `Z` or `+hh:mm`** (Jon, 26 Oct 2026). The Apps Script writes `as_of` with the `XXX` pattern, which prints
`+01:00` in BST but `Z` while London is on GMT. Until 26 Oct the validator accepted only `+hh:mm`, so from the clock change on 25 Oct
every scheduled run failed at "Fetch, validate, commit" (`as_of '2026-10-26T11:31:31Z' is not an ISO time with an offset`), four
runs in a row, the file stuck at 24 Oct 20:46 and the count 16,356 against a live 17,184. `Z` is `+00:00` in ISO 8601 and RFC 3339, so the
validator was wrong, not the script. Every reader of `as_of` was checked: the validator (now `Z|[+-]hh:mm`; "is today" is
the instant's date in London, whatever offset it is written in), the loader (`Date.parse`, which reads both), the Apps Script test and the
loader self-test each carry cases for `Z`, `+01:00` and the exact 26 Oct payload.

**The alert route for a failed scheduled job is GitHub's own e-mail, which Jon filters** (Jon, 26 Oct 2026; GitHub Issues stays off, so
nothing opens an issue). A failed run of `answer-counts`, `scheduled-watch` or `check-site` on main sends a GitHub e-mail, and the four
failed answer-counts runs of 25 and 26 Oct each sent one: they were buried among the rest, not missing, so Jon filters them in Gmail.
A schedule GitHub never starts sends nothing, so `.github/workflows/scheduled-watch.yml` runs daily at 07:50 UTC and fails, with a plain
reason (`as_of 2026-10-25T10:00:00Z is 30.0 hours old (limit 24): the daily answer-counts job has not committed a figure since`), when the
committed `schools/assets/answer-counts.json` is over 24 hours old (`fetch-answer-counts.py --check --fresh`; its selftest plants stale files in every offset form). That failed run is
its own alert. The check-site's `--check` enforces the 24 hours only in a scheduled run (`GITHUB_EVENT_NAME == schedule`), so a push or a pull
request never goes red because the daily job is behind; the nightly schedule (01:47 UTC) enforces it daily.

**The homepage remembers its last live figure for the session** (Jon, 26 Oct 2026, option b). After the live figure is shown it is stored in
`sessionStorage` (`maffsAnswerCount`: the figure and its `since`, on the viewer's own device, never sent). On load the count starts from it
when it has the file's `since`, is at least the file's figure and is no more than the live one; otherwise from the file's figure, as before.
Never animated down, no animation under reduced motion, every storage read and write in try/catch (blocked storage behaves as no memory).
Game start screens show the daily figure only and never touch it.

### 7.5.6 Burst mode: a game as a short run from The 6 P's (Jon, 24 Oct 2026; contract BURST)
The 6 P's (the exam route, architecture (b)) sends a student into a real game for a few answers and takes them back.
`schools/assets/burst.js` is the one shared module: a game opts in with one deferred line after `analytics.js`
(`scripts/check-burst.py` holds the list of adopted games, 31 on 24 Oct 2026, and fails a page that loads it and is not
on it). **The link:** `/games/<slug>/?burst=N&from=six-ps&topic=<id>`, with the game's own `?level=` (MaffsLevel) and
optionally `&mode=<name>`. `burst` is 1-10, `from` is exactly `six-ps`, `topic` is `[a-z0-9-]` up to 40; anything else and the
module does nothing at all (no wrap, no element, no press; `MaffsBurst.active()` is false). **The count:** it wraps the
global `mfg()` (so it loads after `analytics.js`); every call goes through unchanged, and each `question_answered` is
counted (right when `correct` is true), so no game carries counting code. After the Nth answer a fixed bar at the foot of the
screen, portal navy, 44 px controls, says "That's N. Back to The 6 P's (R of N)" and links to
`/the-6-ps/?done=<topic>&r=<R>&n=<N>`; the game is not stopped, the page keeps room for the bar, and the counts freeze at N.
**Stages:** `?mode=<name>` presses the start screen's `[data-mode="<name>"]` button once and nothing else;
`&stage=<value>` (BURST-STAGE, 25 Oct 2026) then presses the start screen's `button[data-stage="<value>"]` once, the mode
first if both are given, using the button's own value (free-daily-pizza `1`-`4` and `mixed`, simultaneous-solver
`stage1`-`stage5`). Both presses only select; the game's own Start button is never pressed. If no such button appears within
3 s the game opens normally and one `console.warn` names `stage=`. A game with neither opens at its level only (the list
is in `check-burst.py` `NO_MODE` and the handover). **Leaderboards:**
a burst never writes: `firebase-leaderboard.js`'s `submitScore` returns at once (no initials, no board, no ticker entry) and
`score-history.js`'s `record()` keeps nothing, both on `MaffsBurst.active()`; a game that keeps its own best in
`localStorage` (index-laws, factor-race, distinctly-average, trig-worms, quadratic-factoriser) is not reached and only writes
it at the end of a full run. A game that does not report `question_answered` cannot be adopted (constructions-lab, non-scored):
counting is never added to a game. **Privacy:** no change; the return link carries a topic id and a score, and nothing is
stored or sent. Tested by `scripts/check-burst.py` (each adopted game played for five answers in Chromium; four plants).

### 7.5.7 The fold components: shared layout that keeps the answer controls above the fold (Jon, 26-27 Oct 2026; contract FOLD-COMPONENTS)
The phone rule (§7.6.1) and the laptop rule (R2) are met by shared components, never a per-game patch: one stylesheet,
`schools/assets/fold.css`, which `theme.css` imports (as it does `calculator.css`), so every game on the theme has them, and
which a game not yet on the theme links alone, **after** its own `<style>`, adopting only the components it needs by class.
Linking the whole theme would change such a game's fonts and page colours, which this contract may not do. Every rule is
scoped to its own class, so a page that uses none is unchanged; colours come from the page's tokens, with neutral fallbacks.

- **The reference card** (`.maffs-ref`, §7.6.2), moved here from `theme.css` unchanged in behaviour. A game's help or reference
  panel that sat open above the question becomes the card, collapsed below the options while asking. Its collapsed label is the
  panel's own existing title (Index Laws' "Quick Reference", SUVAT's "— THE 5 SUVAT EQUATIONS —"), so no wording changes and a
  title that states something the question relies on (Log Laws' "log means log₁₀", SR-17) stays on screen. After a wrong
  answer it opens where it fits: the open copy shows only when the question box holds Next (`:has(.maffs-next)`) and the
  screen is at least 601 px wide and at least the game's measured height (Next with the card open, plus the 40 px footer,
  plus 60 px for a longer explanation than the one measured); elsewhere it stays collapsed.
- **Options two to a row** (`.maffs-options` on the option box, with `schools/assets/fold.js`; ruling R3): two to a row only
  when every option fits on one line without wrapping at that width, with tap targets at least 44 px; otherwise one to a row.
  `fold.js` decides by measuring the rendered options (each held to one line while measured; one that is wider than its half of
  the row would have wrapped), never by counting characters, and decides again only when the options are replaced, the fonts
  finish loading or the box's width changes: never while a student reads the feedback.
- **The compact header** (phones, 600 px and narrower): `.maffs-compact-header` on the header bar (less padding top and bottom,
  tighter sides and gaps) and `.maffs-compact-bar` on a score bar or HUD (each label-and-value pair on one line). The same
  content, nothing hidden, no tap target smaller.
- **Applied** group by group (reference panels, four full-width options, figures), each game's before and after recorded in
  `docs/audits/fold-components-2026-10-27.md` and its entries taken off the lists in `scripts/phone-fit-state.json`.

### 7.5.8 Site navigation: the back link and the margin logo (Jon, 21 Nov 2026, 11:03-11:04; contract SITE-NAV)

**The back link goes back to the hub the student came from.** Every page's `a.back-link` is written in its HTML, and most
go to the front screen, so a student who opened a game from OP for Secondary was sent to the front screen. One shared
script, `schools/assets/site-nav.js`, linked on every page with an `a.back-link` (`scripts/apply-site-nav.py`), reads
`document.referrer` in the page. When it is a same-origin page in its `HUBS` map (path to label, each label from the
hub's own title), every `a.back-link` goes to that hub and reads "← Back to <label>"; the hub is remembered for that page
in `sessionStorage`, so a reload or a `?level=` switch keeps it. Opened directly, from another site or from another game,
nothing changes: every link stays exactly as written. Nothing is sent anywhere. Other scripts read `window.MaffsNav`
(`backHref`, `backLabel`, `shortLabel`): `stage-exit.js` gives its row link and HUD home link the hub, in its short form
("← OP for Secondary", as its "← Games" is short: STAGE-EXIT-LABEL). No game's header or back-link markup is edited, except that 14 games whose link was `<a class="back">` (differentiation-duel, distinctly-average, factor-race, fraction-equivalence, index-laws, integration-duel, log-laws, modular-battle, percentage-flip, prime-factorisation, quadratic-factoriser, split-it, suvat, trig-worms) now carry `class="back back-link"` (BACK-LINK-CLASS, 24 Dec 2026), so site-nav.js and stage-exit.js see them; their own `.back` look is unchanged. The last two pages with another markup, boolean-blitz and truth-will-set-you-free (`<a class="home-btn">`), carry `class="home-btn back-link"` (EXIT-CONTROL-HOME-BTN, 28 Dec 2026), their `.home-btn` look unchanged.

**The margin logo.** A MaffsGames logo (`schools/assets/favicon.svg`, the mark on its navy tile, one of check-logo.py's registered copies) links to "/",
fixed top left, named "MaffsGames home". It shows only while nothing the page paints comes within its clear space
(measured, never a width guess: a fixed element where it is, anything in the flow by its left edge at any height), and
only on a fine pointer, so never on phones or tablets; re-measured on load, on resize and after each click, key or touch (never on a timer or every DOM change: a page's own ticking clock would re-measure it every second). A page that shows
a logo of its own carries `<html data-site-logo="off">`, each listed with its reason in `scripts/check-site-nav.py`.

**The game's name during play** (contract GAME-TITLE-IN-PLAY, Jon 24 Nov 2026). Most games write their title inside the
start screen, so it went when Start was pressed. On a computer the name now stays: `site-nav.js` shows it as plain text
beside the margin logo, top aligned with it, only while the logo shows (so never on a phone or tablet, and never on a
page that opts out of the logo) and only while the page's own title is not showing: hidden when the page's first `<h1>`
is rendered, or when any rendered text on the page equals the name. Its width is the measured free margin (from its left
edge to the nearest thing the page paints, by the logo's own measure, less the logo's clear space; no width guess, no
breakpoint); it wraps to at most three lines, and does not show where the name needs more or the free width is under
120 px. It takes the body's own font and colour (15 px, weight 600), is not a link, is `aria-hidden` (the page's
`<title>` names the game) and is re-measured exactly when the logo is. **The roster is the name's source:** the tag on
every roster game's page carries `data-game-name`, the roster's Game column for that slug, written by
`scripts/apply-site-nav.py` and held equal in CI; nothing is fetched at run time (`data/` and `.claude/` are not
published). **Every roster game page loads `site-nav.js`**, with or without an `a.back-link`. No game's markup changes
beyond that tag. `window.MaffsNav.gameName` is the name; `MaffsNav.nameHiddenBy` says why the label is hidden.

**Checked:** `check-site.py`'s site-wide part holds every page with an `a.back-link`, and every roster game's page, to
loading `site-nav.js` once; every roster game page's `data-game-name` to the roster's name exactly (and no page outside
`games/` to carrying one); every page outside `games/` that links to a game to being in `HUBS`; and the opt-outs to
their reasons. `check-site-nav.py` plays the rule in Chromium (from a hub, reloaded, on a level switch, direct, from
another game, stage-exit's links, the logo by an independent hit test at 1920x1080, 390x844 and a 768x1024 tablet; the
name label on a light and a dark game at 1280x720, absent while the page's title shows, present after Start, never over
anything the page paints by an independent hit test, at 4.5:1 or better against the body's background, and absent on a
phone, a tablet and wherever the logo is hidden or off), with planted faults caught.

### 7.5.9 Large screens: every game fills a big screen (Jon, 1 Dec 2026; contract LARGE-SCREEN-RULE)
Every game loads the shared large-screen layer (`schools/assets/large-screen.js`), which scales the page up on a large window within the rules in its header: never smaller than a 1280 x 720 laptop's room, never across the page's own breakpoints, never past its measured height need. A new or rebuilt game joins it in its own build: on MIGRATED in `scripts/check-large-screen.py`, measured by `scripts/measure-large-screen.py` and tagged by `scripts/apply-large-screen.py`, never by hand. The other games are on that check's NOT_YET list, which may only shrink; they join in batches. A page stays off only with a reason on the check's OPT_OUT list. A page that places things from the pointer's position joins held at zoom 1 until a measured test puts it on POINTER_VERIFIED (rule e).

A page or verifier that sizes or places anything from the window, a box or the pointer converts screen px to the page's px with `MaffsLargeScreen.toPage()` (or divides by `MaffsLargeScreen.zoom()`), never by its own reading of the zoom; `scripts/check-large-screen.py` rule 8 fails any other reading (Jon, 2 Dec 2026; contract LARGE-SCREEN-ZOOM-HELPER). The layer reads a second height need measured in Aa and uses it while Aa is on, and fires a resize event whenever it changes the zoom, so a page that lays itself out on resize follows the zoom (Jon, 2 Dec 2026; contract LARGE-SCREEN-AA-REFRESH).

### 7.5.10 The game column: every game is as wide as the screen allows (Jon, 16 Dec 2026, 19:22-19:24; contract GAME-WIDTH)
A game's column width is decided once, in `schools/assets/theme.css`, not by each page. A page takes it with `data-game-width` on `<html>` (beside `data-theme`) and sets no `max-width` of its own on its `.container` or `.panel`: the container is `--game-width`, `min(1100px, 100%)`; a panel inside it fills it; reading text (a question, a feedback line, a worked step, a start-screen paragraph) keeps `--reading-measure`, 70ch, on the column's left edge; answer buttons, option grids, the HUD and tables take the full column. `scripts/check-game-width.py` (CI) holds theme.css to the rule and every page that opts in to not fighting it. **A new game is built on it.** A game moves onto it in its own migration PR (§7.5.1), with its phone fit and large-screen need re-measured; a page whose layout depends on a fixed width (a canvas sized from the column, absolute positions, drag code reading widths) stays on its own width and the PR says why. The large-screen layer (§7.5.9) is unchanged: it still zooms a window of 1500px or more, and a column that is already the whole window is not zoomed past it.

## 7.7 What the site publishes — SITE and INTERNAL

GitHub Pages builds `main` with Jekyll and publishes every tracked file except dot-paths
(`.claude/`, `.github/`), `_`-prefixed paths and the `exclude:` list in `_config.yml`. Until
October 2026 there was no `_config.yml`, so `CLAUDE.md`, `docs/`, `scripts/` and `data/` were all
public web pages on maffsgames.co.uk.

- **Every tracked path is SITE or INTERNAL.** SITE is what a live page needs at runtime or by link:
  the pages, `schools/`, `escape-rooms/`, `games/`, the root files, and `docs/art/` (the escape
  rooms' pictures). Everything else is INTERNAL and is excluded in `_config.yml`.
- **A live page must never fetch, load or link an INTERNAL file.** It would 404 on the live site.
  Anything a page needs belongs under a SITE path.
- **Classify every new top-level path, and every new kind of file in `docs/`, in both places**:
  SITE in `scripts/check-publish-scope.py`, or INTERNAL in `_config.yml`. Jekyll has no allow-list,
  so the check fails CI for any published file outside SITE, any excluded SITE path and any SITE
  reference to an unpublished file. Do not add a `.nojekyll`: it would publish every INTERNAL path again.
- **No personal contact details in the repo.** The repo copy of the Apps Script holds a placeholder
  for the report address (`docs/apps-script-redeploy.md` says where it is set).

## 7.8 CI: what runs when (Jon, 4 Oct 2026)

A game is listed only after Jon signs off its look; the roster records it; `check-look-signoff.py` enforces it. Game illustrations follow §11.6 and live in `games/<slug>/assets/`.

**Why it changed.** The repository is public, so GitHub Actions minutes are free; the cost of a check is
the wall-clock time a PR waits. Every PR used to run every content verifier (Just Pythag It, Bruv alone is
about 9 minutes) whatever it touched, and the full suite was run again locally on Windows first. The cost
grew with the number of games, not with the size of the change.

**The CI image (CI-IMAGE, 14 Dec 2026).** Check jobs run `ghcr.io/orthogonalmaffs/playwright-python`, GitHub's copy of
`mcr.microsoft.com/playwright/python:v1.63.0-noble` made by `.github/workflows/ci-image.yml`, pinned by index digest
`sha256:72bd171a9ffc2b4b59532aaa6210e21014d07093120dc25528870c0b840da1f0` (Microsoft's registry stalled jobs in "Initialize containers" on 14 Dec).

| **Run** | **What runs** |
| --- | --- |
| Pull request | Every site-wide check (tiers 1-2 in four shards, links, footer, theme, publish scope, verifier coverage, spec map, public claims, tax year, /essentials/, student labels, calculator; tier 4 bank extraction and lint; the shared-asset tests; leaderboard coverage), plus the content verifiers `scripts/ci-deps.py` selects for the files the PR changes |
| Push to main (every merge) | What the merge's own change selects (CI-SPEED, 15 Dec 2026): `ci-deps.py --push`, the same rules as a PR, from the merge's diff against its parent (or the push's `before` commit when a push carried several). A change to CI, a path in no known area, a merge commit with two parents, an unreadable parent or a forced push runs **everything** |
| Nightly (`schedule`, 01:47 UTC) and manual (`workflow_dispatch`) | **Everything**. GitHub starts schedules late (hours, 14 Dec), so Project Claude's scheduled task may also start a dispatch on main at 01:47 UK; both count as full runs for merge-pr.py (b'') |

- **The selection is derived, never kept by hand.** `scripts/ci-deps.py` reads the checks (the site-wide
  jobs from `check-site.yml`, the "Content verifiers" groups from each script's `# ci-line:` header, §7.8.2;
  a content group is per-game, every other group site-wide) and works out each verifier's dependencies: the script and the local modules it imports;
  the repo files its literals name; each game it names (its whole folder, and every local file the
  game's page loads, followed through the shared JS and CSS); and any path its own `# ci-deps:` header
  names. A changed file selects every verifier
  that depends on it. A change to CI itself (`.github/`, `scripts/ci-*`, `requirements*.txt`) or a path
  in no known area runs everything. A verifier whose dependencies cannot be derived (it names no page and
  is not a library's self-test, or its pages load a file through a computed path) always runs; none does
  today. `python scripts/ci-deps.py --explain` prints the map.
- **Proven on every run:** the plan job runs `ci-deps.py --selftest` first. A change to one game's page
  selects exactly the verifiers that name that game; a shared asset selects every verifier whose game
  loads it; CI files and unknown paths select everything; a docs-only change selects none; every verifier
  is reachable from its own script.
- **The gate.** The `gate` job passes only if every job in the run passed (none failed, cancelled or
  skipped). It is the one check branch protection should require when Jon adds it.
- **Triggers.** `push` runs on main only (a branch's commits are checked through its PR), so a PR no
  longer runs every job twice; a new push to a PR cancels its running checks; runs on main are never
  cancelled. A red run on main or on the schedule is the signal: GitHub marks the commit and emails the
  workflow's owner.
- **Before pushing:** `python scripts/check-changed.py` runs the verifiers `ci-deps.py` selects for the
  branch, the fast site-wide checks, and the shared-asset tests when `schools/` changed; CI runs the rest.
  `--full` still runs everything locally, but is not required. Known Windows-only differences from CI:
  todo §4 item 18. **Heavy checks reached only through a shared file are deferred to CI** (contract
  CHECK-CHANGED-DEFER, 23 Oct 2026): `check-changed.py` lists them with the shared file that reached them and in the PR
  line; nothing is skipped (CI runs every selected check on the PR and the Gate requires it), and `--all-heavy` runs
  them locally; a game's own page, always-run checks and a CI-file change plan exactly as before.

### 7.8.1 The CI layout: shards and parts (7 Oct 2026)

**Why.** Measured on 7 Oct 2026, runs started within seconds (no queue): the time went on run length. A PR
took about 8 minutes, because tier 1 and 14 more checks ran one after another in one job ("Tiers 1 + 2",
6.5 minutes). Main's full run took about 10.5 minutes, because Just Pythag It, Bruv's verifier ran alone
for 9m41s, and group B for 8 minutes. Nothing a check checks changed; only where it runs.

| Job | What it runs |
| --- | --- |
| Tiers 1 + 2 (shard 1/4 .. 4/4) | `check-site.py --shard i/4`: page k of its stable page order goes to shard (k mod 4) + 1, with all its level loads, level controls and phone-width checks. Tier 2, the roster-gap notes and the phone-overflow entries that name no page run once, in shard 1. Each shard first runs `--shard-selftest 4`: the four shards together are the unsharded page list, no page in two, and the workflow runs all four. |
| Site-wide checks | links, footer, theme, publish scope, verifier coverage, spec map, public claims, tax year, /essentials/, student labels, calculator, content safety, teacher line, search titles, findings register, quoted figures |
| Tier 4 layer A | bank extraction and its lint (together: the lint reads what the extraction wrote) |
| Shared asset tests | Next control, section clicks, answer.js, calculator, keypad |
| Content verifiers 1..n and Answer lock L1..Ln (the `content` job) | the per-game verifiers, selected on a PR (above), and the answer-lock parts, which always run (CI-SPEED, 15 Dec 2026: ci-deps cannot derive their dependency, because `check-answer-lock.py` reads the roster at run time; todo CI-DEPS-RUNTIME); since contract V the matrix is built in the plan job from each script's `# ci-line:` header (§7.8.2), not listed in the workflow, and since CI-BALANCE (9 Oct 2026) packed from measured times (below), not named by hand: the A, B1-B4, C1-C4, D1-D2, E and E2 groups this row described are gone, though their scripts' parts are as described here. C1-C4 are Just Pythag It, Bruv's `--part 1` .. `4`, dealt by measured cost; each first runs `--part-selftest` (the parts are exactly the unsplit task list, nothing twice, and CI runs every part). D1-D2 are Equation Builder's `--part 1/2` and `2/2`: each classifies every second candidate arrangement of every question (one question is 60% of the time, so it is split by candidate, not by question); the whole-question checks and the planted-fault self-test run in D1, and the self-test proves the two parts together fail exactly where the whole run does. B1-B4 were group B cut by the slowest time each line had taken (runners vary up to 1.8x). |
| Regenerate REGISTER.md | push to main only, after the Gate (§0.4) |

**Timings** (GitHub-hosted `ubuntu-24.04`, 4 CPUs):

| Run | Before (7 Oct 2026) | After |
| --- | --- | --- |
| One-game PR, longest job | Tiers 1 + 2, 6m34s (run 8m13s) | 3m03s, Tier 4 layer A (every site-wide job 1m40s-3m03s; a selected verifier adds its own job: most under 4m, Equation Builder 4m48s, B1 4m51s); run about 4-5m |
| Main's full run | 10m42s (C 9m41s, B 8m03s, Tiers 1 + 2 6m15s) | 5m45s (PR #95, which ran everything: B1 4m51s, D 4m48s, B2 4m30s; shards 1m40s-2m18s) |

The same evening (queue item 2) every content job was brought under 4 minutes: B in four, C in four, D in two.
Measured on the full run of the PR that did it (#103): every job 3m38s or less (A 3m38s, B2 3m29s, C4 3m10s, D1/D2 1m56s/2m03s); the whole run 4m47s (main after #99: 6m19s, with D 5m23s and B2 4m33s).

**Groups are packed from measured times (contract CI-BALANCE, Jon, 9 Oct 2026).** Until then each verifier
named its group by hand, and groups filled and drifted as verifiers were added and pages grew: on 9 Oct group E
reached 9m04s of its 9m budget and turned main red after #211 though no verifier in it had changed, and B4 stood
at 5m17s of 6m; each fix was another hand-made group (B5, E2), which only bought time. Now:

- **A ci-line names only its tier** (content, or `lock` for the answer-lock parts). `scripts/ci-groups.py` packs
  each tier's lines into as many groups as it takes, from each line's seconds on main's last full run
  (`scripts/ci-timings.json`) plus the job's setup, so that **every group is estimated at most 70% of its
  budget** (the budget is 75% of the timeout: where the workflow warns about a group, TIMING-GATE). Content groups have a 6-minute
  timeout: packed to 3m09s, failed past 3m36s, so every content job stays inside 4 minutes. Answer-lock parts
  are one line each, too long to share a job, on a 10-minute timeout; since SHARD (below) their number is chosen
  from their games' times.
- **A line with no recorded time counts as its tier's default** (content 120 s, lock 300 s) and is flagged
  (`ci-groups.py --check` lists it) until a main run times it.
- **The timings are the median of the last 5 main runs, and the timings job commits only a pack that passes
  `--check`** (CI-TIMINGS-MEDIAN, 12 Oct 2026). `scripts/ci-timings.json` keeps those runs under `history` and its
  top-level `setup` and `lines` are their medians, so one slow run moves nothing. **Why:** main run 785 had one slow
  group, recorded a 125 s setup against 18-28 s in the eleven records before it, and the repack against that left
  twelve groups past 80%, so `--check` failed on main and on every PR in both lanes; and because the timings job
  runs only after a green Gate, main could not repair itself. The job now runs `ci-groups.py --record-and-pack`,
  which works the pack out in memory, applies `--check` to it and writes neither file if it fails.
- **The pack is stable.** `scripts/ci-pack.json` holds each line's group; a line moves only when its group would
  pass 70% (the fewest, smallest moves) or it is new (it joins the group with the most room), so job names do
  not churn.
- **CI fails, on every PR, when any group is estimated past 80% of its budget** (`ci-groups.py --check` in the
  plan job), naming the group and its largest lines. Packing keeps every group under 70%, so only a single line
  too long for any group can fail it: divide its script into work units (`# ci-shards`, below).
- **A line past 70% of its group's budget is a split candidate: it fails only the PR that selects it, and a slower
  setup alone is a warning, not a failure** (LINE-LIMIT-SCOPE, Jon's ruling 21 Oct 2026, which replaces PER-LINE-LIMIT's
  wording of 20 Oct that `--check` fails any such line on every PR and that the timings job refuses a pack holding one;
  PER-LINE-LIMIT itself replaced his temporary ruling of 20 Oct that "main's red from the timings job alone does not
  block merges"). **Why (20 Oct):** the packer moves lines between groups but cannot split one, and a group's estimate
  is the median setup plus its lines' medians. Content verifiers 1 and 2 each held a single line (Just Pythag It, Bruv
  part 4, 164 s; Free Daily Pizza, 171 s) at 68% and 71% of a 270 s budget; when setup ran 53, 59 and 87 s (main runs
  39390699573, 39398807202, 39401811389, against about 20 s before and since) the estimates crossed 80%, the timings
  job refused the pack, and main went red with no code change to blame. **Why (21 Oct):** PER-LINE-LIMIT set the line
  limit equal to the pack target, with no margin, on the moving median setup, so a line at 69% tipped over on noise.
  Main run 39559284220 (#472, docs only): Shape Shifter's median went 155 to 158 s and the setup median rose to 57 s,
  putting four unchanged lines over the limit (Shape Shifter; Equation Builder part 1; Just Pythag It, Bruv part 2;
  Answer lock part 1); the timings job refused the pack and main went red; a pack that had committed would have failed
  `--check` on every PR. Now:
  - **On main (`ci-groups.py --record-and-pack`, the timings job) a line over the limit never refuses the pack.** It is
    printed as a warning (`::warning::`) and written to `scripts/ci-pack.json` under `split-candidates` (label, median,
    setup, percent) for the lane that splits it, and the pack commits. Only the group rule refuses a pack (an estimate
    past 80% until MAIN-WARN, 25 Oct 2026; past 100% since, below).
  - **On a PR (`ci-groups.py --check`, the plan job) a line over the limit fails only if the PR's selection includes
    its verifier**, as the plan job selects (`ci-deps.py` `select()` on the files changed since the PR's base, which
    `--check` reads from the run's own event, so the plan job's interface is unchanged). Any other line over the limit
    is a warning naming it as a split candidate. **A PR whose selection is everything (a CI change or an unknown path)
    warns on every line over the limit and never fails on one** (Jon, 21 Oct 2026): only a PR that selects a line's
    verifier for a reason of its own fails on it. The selection costs `ci-deps.py`'s dependency map (about a minute in
    CI), so `--check` computes it only when a split candidate exists; the plan job then takes about 3m16s of its
    5 minutes (Jon: acceptable). A line with no timing is not judged until a main run times it.
  - **When the timings job's pack is refused, it says why.** If the same pack passes at the previous pack's median
    setup (the committed `ci-timings.json`'s), only setup moved it: the job warns, commits nothing (exit status 2 from
    `--record-and-pack`, which the workflow reads as "stop") and does not fail. Any other refusal (a group past 80%
    whatever the setup was) still fails the job. The 70% and 80% figures, the budgets, `HISTORY` (5) and how setup is
    measured (the longest group's, per run) are unchanged.
  - Done in the same contract: Free Daily Pizza is now two lines (part 1 static, daily seed, UI play and the
    fault-injection self-test; part 2 every item at three phone sizes, with two planted phone faults of its own), and
    Just Pythag It, Bruv part 4 is parts 4 and 5 (WebKit, play-through and the self-test moved to part 5).
- **A PR is also judged on its own run's measured times** (PR-MEASURED, Jon's ruling 25 Oct 2026): the "PR budget
  (measured times)" job runs after the content groups on every event and the Gate needs it. `ci-groups.py
  --check-measured` reads the run's `ci-timing-*` files and judges each line the PR selects at the larger of main's
  median and this run's time, and a line with no median (new or renamed) at this run's time; every other line keeps its
  median and the setup stays main's median. It repacks and applies `--check`'s own 70% and 80% rules, naming the line,
  its main median (or "none"), this run's time and its group. **Why:** `--check` runs before any verifier, so three times
  a line passed its PR and turned main red after merge (#515; #525, caught only on #527; #526's renamed Shape Shifter
  line, estimated at the 120 s default, took 205 s). Not a pull request, or no verifier ran: it says so and passes.
- **On main a group over budget is a recorded warning; it fails only a PR that selects it** (MAIN-WARN, Jon's ruling
  25 Oct 2026, reversing CI-TIMINGS-MEDIAN's fail-on-main between 80% and 100%). The main timings job writes the timings
  and the pack whatever group passes 80%, lists each in `scripts/ci-pack.json` under `over-budget` (group, estimate,
  percent, its largest lines and their scripts) with a `::warning::`, and passes. A group past 100% of its budget (`HARD`,
  75% of its timeout) still refuses the pack and fails. On a PR (`--check`, `--check-measured`) a group past 80% is a
  fault only when the PR selects a script with a line in that group (the base unreadable counts as everything); a
  run-all change warns (Jon, 21 Oct). **Why:** runner speed differs by about 25% between regions; #526's Shape Shifter,
  unchanged, took 163 s on its PR and 205 s on main (Content verifiers 34 at 82%), the timings job refused the pack and
  main went red, blocking every merge, while the group's timeout (6 minutes) was far off (PR-MEASURED's replay).
- **The play checks play what changed** (CHECK-DIET, Jon, 2 Jan 2027). `check-large-screen.py`, `check-answer-lock.py` and
  tier 3 play only the games a pull request or a push to main touches (`ci-deps.py play_games()`: a game's own files, its
  verifier, its entry in `data/large-screen.json`, its roster row, or a file its page loads). A change to a play check's
  own code, to CI, or to an unknown path plays every game, as does the nightly. The one switch is `MAFFS_GAMES`, read by
  `ci_shards.py`. A partial selection is packed on its own, so one game does not start the library's jobs. Accepted limit:
  a fault in a game the pull request did not touch is found by the nightly. `check-large-screen.py` plays each page at
  2560x1310, normal and Aa (Firefox and WebKit for `POINTER_VERIFIED` only), and reads its zoom of 1 at 1366x650; whole sessions and the other sizes were
  retired (in a week they found two Next buttons 11 and 14 px low for most of its 232 machine minutes).
- **A test is proved when the test changes** (CHECK-DIET, Jon, 2 Jan 2027). Plants and self-tests run when their script, or
  a module it imports, changes (`ci-deps.py plant_scripts()`, `MAFFS_PLANTS`), not when a game does and not nightly. The
  one switch is in `ci-groups.py`: a `--selftest` step beside a real step is dropped, a script's own `--no-selftest` or
  `--no-plants` flag is added, and `ci_shards.py` drops units named as plants. A script whose self-test is all it has keeps
  it. A plant's last known time is kept in `ci-timings.json` so a run that needs it is still sized for it. A roster change
  selects the games whose rows changed and every check that reads the roster whole.
- **A verifier replays the layouts its page has** (CHECK-DIET, Jon, 2 Jan 2027). `bc.replay_sizes()` keeps one small phone,
  one wide screen and each further size at which the page's own media queries give another layout. It only drops sizes.
  phone-fit measures the rest.
- **A long verifier's parts are chosen by `ci-groups.py` from its work units' times, never by hand** (SHARD, Jon's
  contract 27 Oct 2026). The verifier declares `# ci-shards: [<tier> |] <label> | <args> | <parts until timed>`, lists
  its work as named units and runs the slice `--shard i/k` gives it (`scripts/ci_shards.py`, re-exported by
  `bank_common`: `bc.Shard`, `bc.shard_args`); each unit's time goes to the group's timing file and the timings job
  keeps the medians (`ci-timings.json` `units`, and each verifier's per-part `overhead`). On every repack `ci-groups.py`
  takes the fewest parts whose every estimate (overhead plus its units, dealt largest first to the lightest part) plus the
  median setup is at most 75% of the per-line limit, keeping the previous number while it fits and is at most one more
  than needed (`ci-pack.json` `shards`); the lines are "<label>, part i of k". A part that grows past that is re-divided
  on the next repack; a part still over the limit holds a unit too long to share one, and the split candidate names it.
  The deal is a partition by construction (its self-test), so no verifier checks its own parts. A `# ci-line` that
  passes `--part` is refused by `ci-groups.py` (two new verifiers arrived hand-split on 27 Oct, after the migration). **Why:** the packer
  moves lines and never splits one, and each verifier split itself by hand, so the first PR to run a grown part went
  red: Shape Shifter on 26 Oct (a part grew), Just Pythag It, Bruv on 27 Oct (the setup median went from about 20 s to
  46 s). The setup rise was every container job fetching two pinned DejaVu font packages from Launchpad (5-7 s a job
  until 26 Oct, then up to 84 s); they are now unpacked from `scripts/fonts/dejavu/`, checksum-pinned.
- **After every full run on main the "CI timings and pack" job** records that run's times and repacks, and
  commits both files if they changed (`[skip ci]`, as the register job does).
- "70%" and "80%" are of the budget, not the timeout (Jon's own wording, 9 Oct: "kept to 70% of the budget,
  CI fails at 80%"). Of the timeout they would sit either side of the 75% at which the workflow already fails a
  job, and the 80% check could never fire before the job had failed.

**Rules that keep it fast.** What blocks and what warns (contract TIMING-GATE, 14 Oct 2026, from `docs/handover/ci-timing-diagnosis.md`, 160 runs): BLOCKING is the packing judged on recorded medians (a group estimated past 80% of its budget fails `ci-groups.py --check` on every PR and in the main timings job) and each job's hard timeout (`job_timeout`: 16 minutes for a content group, 20 for an answer-lock part, 18 to 20 for the site-wide jobs) against a hang. WARNING, never failing, is a group past 75% of its timeout on one run's clock (the job summary and an annotation name the group, the slowest line against its recorded median and its time) and the persistence report in the main timings job (`scripts/timing-gate.py`: a verifier whose last 3 main runs are each over 20% and 15 s above the median of the 5 before). Why: the per-run clock failed 2 of 160 runs, both a single-line stall on unchanged code (Equation Builder 260 s against 136 s; Spot the Muppet 290 s against 94 s) and it never saw the one real regression (Probability Paradox 161 s to 210 s, caught by the median on the third slow main run); a gate that fails at random gets ignored. Before this contract: every job failed at 75% of its timeout ("time budget: … split it"). A container job's hang guard is `job_timeout` (the group's `timeout` plus a 10-minute pull allowance, `PULL_ALLOWANCE` in `ci-groups.py`, because GitHub counts the image pull inside `timeout-minutes`), and the group's budget is still 75% of `timeout`, from its own clock, which starts once the container is up (CONTAINER-PULL-TIMEOUT, 12 Oct 2026: on main run 802, Content verifiers 33 spent 379 s initialising against its 360 s timeout and was cancelled before its first step). **No **Timings vary by runner region** (CI-RUNNER-REGION, 15 Oct 2026; `docs/handover/ci-slowdown-401.md`: Equatle 46 to 64 s in Azure centralus, 69 to 79 s in every other region, 17 main runs, no overlap). Each group job reads its region from the Azure instance metadata service (`http://169.254.169.254/metadata/instance/compute/location`, the name the runner prints at the head of its log; "unknown" if the service does not answer) and saves it as a `region:` line in its timing file. `ci-timings.json` records it per run, per line, under `history[].regions` (a record from before it reads as "unknown"); `lines`, the medians, the packer and `--check` never read it. The 75% warning names the region its slowest line ran in, and the persistence report lists the region of each flagged run. **Per-region record** (REGION-HISTORY, 15 Oct 2026): the 5-run history cannot reach 10 runs per region (8 regions appeared in one run), so the main timings job also keeps `scripts/ci-timings-regions.json`, written by `ci-groups.py --record-regions` straight after `ci-timings.json` is settled and committed in the same commit: for each timed line, per region, the **last 10 recorded times** (oldest first; older ones roll off per line per region; a line with no region sits under "unknown"; the last 20 run ids are remembered so a rerun is counted once). A failure writing it is a warning and leaves the file as it was; `ci-timings.json`, its history length, the medians, the packer and `--check` neither read nor depend on it (self-test: 12 runs across 3 regions, 10 kept per region, `ci-timings.json` byte-identical with and without the step). **Not yet done:** comparing a time only with times from the same region, left until there are about 10 runs per region group; until then the flagging rule and its thresholds are region-blind, so a region switch can still read as a rise, and the region shown is how to tell.
"Content verifiers" job may run past 4 minutes** (Jon, 7 Oct 2026): the packer keeps every content group under it (below; each job's summary lists every check's duration;
`check-verifier-coverage.py` reports any content group estimated past 4 minutes from the main run recorded in
`scripts/ci-timings.json`). Since CI-BALANCE the packer cuts the lists of lines; since SHARD (27 Oct 2026) a
verifier too long for one line lists its work units and `ci-groups.py` chooses its parts (above).

### 7.8.2 Two lanes: home and cloud (7 Oct 2026)

Two sessions may work at once, one per lane. Each lane keeps its own handover: `docs/handover/home.md` and
`docs/handover/cloud.md`; a session edits only its own. AGENTS.md's startup list is a fixed pointer to both
and is not edited by fix PRs.

- **Home lane:** shared code, shared assets, CI and canon (contract F's shared fixes, then contract C), and
  every docs PR: `docs/todo.md`, relisting fixed games (batched), the roster's listed section.
- **Branches (Jon, 12 Oct 2026):** GitHub deletes a merged PR's head branch automatically (repo setting), so lanes never delete remote branches; a branch merged before 12 Oct that is still on GitHub is history, not a task. A lane removes its own local branch and worktree with `scripts/end-task.py <branch>` (AGENTS.md, "Checks, merge and cleanup"). **`pr-assets/*` branches are kept permanently** (Jon, 5 Nov 2026): each holds the screenshots a PR's description links to, so deleting one breaks that PR's record; they are never deleted at close-out.
- **Cloud lane:** per-game fixes in games that are currently unlisted (and listed games it has claimed: below), one game per PR, each with its
  verifier, closing its register entries in its own `docs/audits/findings/<slug>.yml`. It never edits
  `schools/assets/`, the shared modules in `scripts/`, the workflow, canon, the roster's listed section or
  `docs/todo.md`.
- **The cloud lane may fix listed games it has claimed on the `cloud-remaining` list in
  `scripts/answer-lock-state.json`** (Jon, 8 Oct 2026, contract CLAIM; the list moved there from the cloud
  handover on 19 Oct 2026, contract ANSWER-LOCK-STATE). It claims one game at a time, before starting it, in a
  commit of its own that adds the game to that list, and removes the game in the PR that fixes it. The home lane
  never claims or edits a game on that list: before building each batch it reads the list on main and drops any
  claimed game. **For a listed game the claim is a process lock only** (Jon's ruling, 8 Oct): `check-answer-lock.py`
  judges it exactly as if unclaimed (a migrated game must pass; a NOT_YET game is reported). The
  reported-not-failed exemption holds only for games in the roster's Unlisted section, so no time bound is needed.
- **A new verifier never edits the workflow** (contract V, Jon, 7 Oct 2026). It declares its CI lines in its
  own file, `# ci-line: <label> | <args>` (one per line it contributes; `&&` in `<args>` runs the
  script again, as `--part-selftest && --part 1`; an answer-lock part is `# ci-line: lock | <label> | <args>`),
  plus `# ci-deps: <paths>` if it depends on something the derivation cannot see, or `# ci-held: <reason>` if it
  is deliberately not run. A line names no group: `scripts/ci-groups.py` packs the groups (§7.8.1). Either lane
  adds a verifier this way; neither edits `.github/workflows/check-site.yml` for it, nor `scripts/ci-pack.json`
  or `scripts/ci-timings.json` (main's "CI timings" job writes both). A tier, a tier's timeout or the packing
  rule, and every site-wide job, stay home-lane CI work. (A hand-made group id from before CI-BALANCE, such as
  `B4 |`, is still read as its tier, so an older branch passes.) (Until then canon reserved the workflow for the
  home lane while the cloud contract had the cloud lane add its verifier's line there: #96, #97 and #100-#102 did,
  and two conflicted with home-lane PRs. Both lanes now follow this rule.)
- **A per-game fix PR edits neither `docs/todo.md` nor `docs/audits/REGISTER.md`:** the register file records
  the fix, and the `register` job regenerates REGISTER.md on main.
- **Neither lane merges while main's last full run is red.**
- **A finished cloud session is closed, not left idle** (Jon, 9 Oct 2026). An idle session from 6 Oct woke on a
  GitHub event on 9 Oct and re-sent its old report as if new. When its last PR merges and its handover is written,
  the session ends; new work starts a new session from the handover.
- **One-off exception, 9 Oct 2026: the cloud lane edited `scripts/ci-groups.py`** to add group E2 (Jon's approval,
  after #211 turned main red with group E at 9m04s of 9m). It set no precedent: CI-BALANCE (#220) replaced hand-made
  groups with packing from measured times (§7.8.1), and `scripts/ci-groups.py` is home-lane CI work again.
- **Before the first push (HOME-LEAN, Jon 15 Nov 2026):** neither lane runs `check-changed.py`; the PR's Gate is the
  check. By hand before the first push: the personal-details scan of the added lines, the commit messages and the PR
  body; the skip-CI word check; the selftest of any script the change touches; the worst-case test where §7.8.4
  requires it. `check-changed.py` stays as an optional local tool for a quick answer on a few checks, never a merge
  condition. Reasons in §12, CLOUD-LEAN and HOME-LEAN.
- **History:** from 4 Oct 2026 every PR ran `python scripts/check-changed.py` before its first push (one PR on 7 Oct
  2026 cost three runs without it). That saving no longer applies: CI minutes are free (the repository is public).
  CLOUD-LEAN (3 Nov 2026) dropped the local run for the cloud lane, HOME-LEAN (15 Nov 2026) for the home lane.
- **Relisting a fixed game** is a home-lane docs PR, batched with others.
- **Contracts are kept verbatim, outside the start-up load** (Jon, 8 Oct 2026, contract CONTRACTS-FOLDER; after a
  `/clear` wiped the cloud lane's only copy of three contracts, and the repo held summaries only). On receipt, each
  contract is saved verbatim as `docs/handover/contracts/<yyyy-mm-dd>-<name>.md`, in its claim commit or its PR's
  first commit; the lane's handover queue holds a one-line pointer to it, never the text; when the work merges the
  file moves to `docs/history/contracts/`. The folder is read only when starting the item it names, never at
  session start: AGENTS.md names the handover files and the current context-size policy.

### 7.8.3 Merging: one command, one guard (Jon, 21 Oct 2026)

"Neither lane merges while main's last full run is red" was a rule each session had to remember; #473 (home lane, 07:28:30Z
21 Oct) merged while main's newest finished run, 39559284220 (#472's push, red on "CI timings and pack (main only)"), had
finished red at 07:13:43Z. It is now enforced by one command both lanes use for every merge: `python scripts/merge-pr.py <number>`.

- **(a)** the PR is open, aimed at main, and its `Gate (every job passed)` is a completed success on the PR's head commit
  (the newest Gate check on that commit wins, so a rerun that passed counts).
- **(b)** main's newest merge is judged by its `push` run, and by its `workflow_dispatch` run only when it has no push run
  (MERGE-GUARD-NIGHT, 27 Dec 2026: on 27 Dec a red nightly on the merge commit replaced its green push run, and a later green
  full run could not clear it). The full runs, nightly or manual, are (b'')'s, in `check_nightly()`: the newest completed one
  must not be red, and the manual runs on the newest merge are read directly as well as from the listing, which can lag. Of
  the runs judged here, none is queued or in progress, and the newest completed one is a success **and every job of that run has finished and none failed** (read from
  `actions/runs/<id>/jobs`, all pages: success, skipped and neutral pass; failure, cancelled, timed_out, action_required are red;
  no jobs, or a jobs call that errors, refuses). A run or job still going is NOT green: `--wait <seconds>` polls for it and is the
  ceiling (a job record GitHub never closes ends in a refusal naming the job, not a hang); nothing assumes it; a red or cancelled
  run is never waited out.
- On success it squash-merges, pinned to the head commit (a) judged, and prints main's head and the run it judged. The merging
  session then waits for main's run on that commit and reports it (above); `end-task.py` runs after, unchanged.
- `--watch` (CLOUD-LEAN, 3 Nov 2026) then watches main's run on the squash commit, up to `--wait`, as (b) reads and judges it, and prints one line last: `GREEN`, `RED: <failed jobs>`, `NOT FINISHED after <n>s` or `NO RUN FOUND`, exit 0 only for green; `--watch-main [<sha>]` (default: the newest merge, (b')) watches without merging.
- **The one rerun, by the script (CI-IMAGE, 14 Dec 2026).** When the run it waits on (a PR's Gate or phone-fit run, or main's run after a merge)
  ends red and every failed or cancelled job died in `Set up job`, `Initialize containers` or the pinned pip install (no check step started)
  on `run_attempt` 1, `merge-pr.py` re-runs the failed jobs once, prints `flake: re-ran <jobs> on run <id> (died in <step>)` and keeps waiting.
  The same when the first step that did not succeed is an artifact upload (`Save this group's timings`, `Upload the full report`; FLAKE-UPLOAD, 17 Dec 2026): every check before it passed. Any other failure, or a second start-up failure, is red. If the rerun is refused (403) it prints `needs Jon: click Re-run failed jobs on run <id>`.
- `--override "<Jon's ruling and date>"` waives (b) only, writes the ruling and the run it overrode as a PR comment before
  merging, and still requires (a). An empty ruling is refused. Only Jon's ruling is a reason to use it.
- `--selftest` replays recorded API shapes: green and green merges; red, cancelled, in-progress or absent main refuses; red Gate
  refuses even with `--override`; the override comment is written; jobs still open, failed, empty, unreadable or over two pages
  are each covered; with the red-main check removed, or the run-only `check_main()` planted, the selftest fails.
- Branch protection on GitHub is Jon's and is not changed by this script.

**(a'') freshness, SMART-GUARD (16 Dec 2026).** A Gate or phone-fit run older than main's newest merge stands unless a merge made since that run began changed a file a check of the PR reads (the ci-deps map for the verifiers its Gate selected, plus the PR's own files), a CI file or a path in no known area, or anything at all when the PR ran every verifier; phone-fit goes stale on a shared path or a game it measured. A check whose header declares `# ci-deps: per-page` (it judges each game's or room's page by itself) ignores another game's or room's own files, but only while every file of the PR that it reads is also in a game's or room's own folder (PER-PAGE-DEPS, 16 Dec 2026). Anything unreadable (compare failed or truncated, over 300 files, a checkout not at the PR's head) is stale. `--override` never waives it. Reason and detail: section 12, SMART-GUARD and PER-PAGE-DEPS.

### 7.8.4 The gate: warn, then enforce (Jon, 27 Oct 2026, contract GATE-WARN-THEN-ENFORCE)

Six stalls on 27 Oct 2026 had two causes. New gate rules failed from the day they came in, before existing code met them:
the per-line 70% limit (#583 blocked on lines it did not touch), merge-pr.py's job paging (HTTP 502 refused every merge),
the 20 KB handover limit (twice). And gating checks were not repeatable: a random draw, and measurements taken before the
fonts settled (red mains after #566 and #576, and on 39b7c99, where The 6 P's phone check typed 0.00004 as "4e-05" whenever
its random draw served that question: #588). The rule, for every lane:

- **New limits and checks warn first.** A new limit or gating check starts as a warning, with a shrink-only warn list of
  what fails it on main when it comes in, and fails only once main passes it. A listed item warns; an unlisted one fails; a
  pull request may remove an entry, never add one, and one that edits the list leaves no entry that passes now. The lane that
  adds a limit clears its warnings. The per-line limit's list is `scripts/ci-warn-list.json` (§7.8.1); main's timings job
  removes each entry whose line passes now, in its timings commit.
- **An empty warn list is removed.** The pull request that removes a warn list's last entry deletes the list and its check's
  warn code in the same change; check-warn-lists.py fails any empty list (Jon, 9 Dec 2026, contract WARN-LISTS).
- **A line with no recorded time is estimated and warned, never failed:** a new or renamed line, or a sharded verifier's
  part whose units no main run has timed. The 70% and 80% rules apply once its first main run records it. Past 100% of a
  group's budget, a time measured on the line's own pull-request run still fails: merged, it would refuse main's pack.
- **Gate changes pass the worst-case test** (in CI's Plan job, `ci-groups.py --worst-case`, since #630, 2 Nov 2026). A
  pull request that touches the gate's own files (`.github/`, `scripts/ci-*`, `scripts/ci_shards.py`,
  `scripts/merge-pr.py`, `scripts/check-context-size.py`, `scripts/check-changed.py`, `requirements*`) also passes the
  budget check on the selection a change to `scripts/bank_common.py` makes, every verifier that imports it included.
- **Gating checks are repeatable.** No random sampling in a gate: every item, or the worst case with a fixed seed. Every
  page measurement waits for the shared settle (`bank_common.wait_settled`). Random samples may appear in reports, never
  in the gate. The conversion is step 4, from Mon 2 Nov (Jon's ruling, 27 Oct): the stub server injects a fixed default
  seed for `Math.random` into every page it serves, each verifier keeps a fixed list of seeds, and a separate nightly,
  non-gating sweep plays fresh seeds and reports any failing seed, which is then added to that verifier's list. Random
  sampling lives only in that sweep. Take a Walk's `Date.now` seed is fixed with it.
- **A failed main run may be re-run once, failed jobs only, by any lane.** A pass on the re-run is reported to the cloud lane
  as a flake and goes on the repeatability audit's list. Known: The 6 P's, Content verifiers 91 (tap timeout, 39b7c99, run
  40570027404, passed on its re-run): a deterministic driver bug that a random draw reached about one run in three (#588).
- **A handover past 20 KB archives itself** (#631, 2 Nov 2026): a warning on a pull request, and after the merge main's
  push run moves its oldest dated entries to that lane's `docs/history/` archive, word for word.
- **The context-size check warns before it fails** (Jon, 2 Nov 2026, contract GATE-RESUME): `check-context-size.py` warns
  on any file held to 20 KB (CLAUDE.md, AGENTS.md, both handovers) once it passes 18 KB, and passes it; past 20 KB it fails.
- **Only the cloud lane changes gate files;** another lane reports what it needs and waits.

## 7.9 Verifier conventions (Jon, 8 Oct 2026)

- **Read a mark from what the page shows, never from a wrapped `mfg`.** analytics.js can replace `window.mfg` after a
  hook is installed, so a verifier that reads the analytics event can see no mark at all (#88's flake, fixed in #89,
  7 Oct 2026, by reading the feedback icon's class, which `showFeedback()` sets synchronously). First written in a
  CLAUDE.md handover; contract CTX.
- Verifiers recompute explanation and hint figures, not just keys (§0.3, "Also recorded with SR-16 to SR-20").
- **Planted faults go through `scripts/plant_common.py` (STALE-PLANTS, Jon, 28 Oct 2026).** A plant whose target is missing, repeated or unchanged
  (`apply_plant`, `apply_re_plant`, `apply_js`) raises `StalePlant` and fails the run as `STALE PLANT: <name>`; a catch needs findings AND no
  error (`is_caught`); a plant is never skipped because its room, game or id is not live (that fails too). Four verifiers counted a plant that
  never applied, or a check that errored, as CAUGHT (correlation-or-coincidence, just-pythag-it-bruv UI faults, test-ga4-summary, the
  escape-rooms rating plants when rugby-mud was not live). Every NEW verifier with planted faults uses plant_common; the older ones migrate
  when next edited (list: `docs/handover/stale-plants.md`). Tested by `scripts/plant_common_tests.py`.

---

# 8. Outstanding Backlog


### 7.9.1 Games read `?level=` through `MaffsLevel` (LEVEL-RESOLVER, Jon, 12 Oct 2026)

Every game declares its levels once with `MaffsLevel.resolve` (§4.5) and reads no `?level=` of its own. `scripts/check-levels.py` (CI, every PR) fails a game that does not, a declaration that differs from the roster (or, for the two games whose level keys are not the roster's, from `LEVEL_OVERRIDES` in `check-leaderboard-coverage.js`), a page that reads `?level` itself, and any internal link, sitemap entry or portal card naming a level its game does not serve. `MaffsLeaderboard.submitScore` refuses a key a declaring page has not declared. A new game is declared from the start: `NOT_YET_AT_START` is closed and `NOT_YET` is empty. A verifier that plants a fault on a game's `?level` line plants against the `MaffsLevel.resolve` call (`verify-screening-room.py`, `verify-unit-converter.py`); one that reads the logged level reads the navigation URL, because `MaffsLevel` normalises `location.search` (`verify-factor-theorem.py`).

## 8.1 Games — Gaps

**None open.** All four items that sat here are built and live — found on 8 September 2026 while
reconciling this document against the repo, having been shipped without the backlog being cleared:

- [x] **Gradient Hunter** — rates of change, Core Maths §3.11. `games/gradient-hunter/`
- [x] **Expectation Station** — expectation, Core Maths §3.9. `games/expectation-station/`
- [x] **Better Value** — cost-benefit analysis, Core Maths §3.10. `games/better-value/`
- [x] **Factor Theorem** — factor theorem and algebraic division, A-Level B6. `games/factor-theorem/`,
  built from `docs/factor-theorem-learn-practice-spec.md` as the first Learn + Practice template

**The lesson, not the list.** Four games shipped and four backlog lines stayed open, in two documents,
for months. When a game closes a gap, clear it in `docs/rules/game-roster.md` **and** §6.1 **and**
here in the same commit.

## 8.2 Games — Content

- [ ] Matrix Crunch question bank expansion (35+18 → 50+50 to meet platform minimum)
- [ ] Escape-room printable packs: pilot (The Kiln Disaster, 7 sets) on an external marketplace; review sales before offering via the site.

### 8.2.1 Bank-first topics (Jon's ruling, 26 Oct 2026; contract PIE-CHARTS-BANK)

A bank built before its game is that topic's source. When the game is built, it imports the bank's generator; it never copies the
questions. Banks drawn from an existing game keep the game as their source.

How it is done: the generator is a seedable module under `schools/assets/` (for pie charts `pie-chart-generator.js`, `MaffsPieCharts`)
that `scripts/gen-six-ps.py` runs to build the bank and that the game later loads; the bank is its output, and the generator's
answers are checked by a separate code path in `gen-six-ps.py` (`pie_faults`, from the question's own data). A bank-first topic's row
in `scripts/gen-exam-topics.py` has no game slug, so its `route` is `null` and The 6 P's leaves out "Want more practice?" for it; when
the game exists the row gets its slug and level.

The second bank-first topic is `percentages-money` (contract PERCENTAGES-MONEY-BANK, Jon, 27 Oct 2026; generator
`schools/assets/percentages-money-generator.js`, `MaffsPercentagesMoney`, checked by `pm_faults` in `gen-six-ps.py`; the game is planned as
"It's on Sale!"). It replaces the coming-soon rows percentage-change and interest-depreciation with one covered row (13.3 marks a series).
All its money is integer pence; stages 1-4 are calculator optional and worked from 10%, 5% or 1%; stage 5 is a calculator stage worked with
the multiplier and always says "to the nearest penny", and no answer is a half-penny.

## 8.2b Leaderboard / Data Integrity — found 21 July 2026, not fixed

- [ ] **higher-power mixed-scoring-mode leaderboard key.** Its two modes
  (Higher/Lower streak, higher-is-better; Pairs, attempts,
  lower-is-better) both write to the same
  `leaderboards/higher-power_{level}` key with no field distinguishing
  them, so a ranked "top scores" list is meaningless as-is (a bad Pairs
  run can outrank a good one). Currently excluded from the leaderboard
  hub's ranking display rather than fixed. A real fix means a
  mode-qualified key or field, which touches `firebase-leaderboard.js`'s
  write path and possibly the RTDB schema — needs your call before
  anyone touches it.
- [ ] **game-roster.md level lists vs. code reality.** Several games the
  roster lists as multi-tier only ever submit under one hardcoded level
  in their actual `submitScore()` call, regardless of what tiers the UI
  offers: `log-laws`, `test-the-claim`, `characteristic-quest`,
  `eigenvalue-extractor`, `eigenvector-engine`, `dimension-checker`,
  `normal-navigator`, `partial-fractions-duel`, `index-laws`,
  `quadratic-factoriser`, `trig-wars`, `trig-worms`, `modular-battle`,
  `circle-theorem-spotter`, `probability-paradox`,
  `correlation-or-coincidence`, `bearing-blitz`, `truth-buster`,
  `estimation-engine`, `equatle`, `52dle`, `prime-or-composite`. Either
  the leaderboard call needs to pass the real per-tier level, or the
  roster's tier claim is aspirational and should be corrected —
  needs a decision, not just a doc fix.
- [x] ~~**truth-will-set-you-free has no site footer at all**~~ **Fixed 2 Oct
  2026 (to-do §1.28):** it carries the standard footer (§7.5.2).
- [ ] **estimation-golf can never appear on any leaderboard.** Its
  `submitScore()` call hardcodes `questionsAnswered = 9` (it's a 9-hole
  game — structurally always 9), but the shared
  `MIN_QUESTIONS_FOR_LEADERBOARD = 10` gate in
  `firebase-leaderboard.js` rejects it before the write ever fires.
  Confirmed via direct RTDB read: zero entries across all 6 of its
  levels. Not a hub bug, not a sort-direction bug — the data has never
  existed. Needs a decision: add a 10th question, add a per-game
  exception to the gate, or accept it stays off leaderboards. Deferred
  by Jon (21 July 2026) — not fixed.

## 8.2c Duplicate-option / distractor-collision defects — found 23 September 2026

**Two different defect shapes, found while scoping the leaderboard gate work above.**

**Shape 1 — no dedupe at all (option collision).** `matrix-crunch:171` and
`formula-unlocked:295` build their options array (`matrix-crunch:306`,
`formula-unlocked:447`) as `shuffle([correct, ...currentQ.d])` with no check that a
distractor doesn't equal the correct answer. This is a different root cause from the
Trig Worms fix (§12, "No rejection sampling") — Trig Worms had a dedupe step
that was too narrow (distractor↔distractor only); these two have no dedupe step of any
kind (correct↔distractor collision). The Trig Worms fix pattern would have caught both,
but there is nowhere to apply it: **no shared option-assembly helper exists on this
platform** — 32 games hand-roll `shuffle([correct, ...distractors])` independently.
- [x] **`proof-builder:232` — fixed 23 September 2026.** The self-correction text was
  inside the *correct* field itself, rendering as a selectable option reading
  `1 + 2 + 3 = 6... actually try 2+3+4=9` against distractors
  `['1+2+3=6','4+5+6=15','10+11+12=33']` — the only option containing prose, giving the
  question away, with the real intended answer (`2+3+4=9`) existing nowhere as a clean
  option. Corrected: `2+3+4=9` is now the clean correct option. A second, independent
  defect surfaced once the prose was removed — two of the three distractors
  (`4+5+6=15`, `10+11+12=33`) were themselves valid counterexamples to the claim, so a
  student reasoning correctly could be marked wrong. Fixed by swapping both for genuine
  non-counterexamples: `4+5+6=15 → 3+4+5=12`, `10+11+12=33 → 5+6+7=18`.
- [x] **The 4th "collision" reference resolved — it was never a 4th file.** `proof-builder`
  came from a separate prose grep, not the collision scan. The collision scan's actual
  four hits are `matrix-crunch:171`, `formula-unlocked:295`, `scale-factor-scaling:162`,
  `unit-converter:163` — the latter two are Shape 2 below, not option collisions; see
  that entry for why they were correctly excluded from the `MaffsOptions` wiring.
- [x] **`formula-unlocked`'s compounding bug — fixed 23 September 2026.**
  `correctVal = correct_override || correct` had silently duplicated `d[2]`. Wired to
  `MaffsOptions.build()`, confirmed correct answer present exactly once post-fix.
- [x] **Two more `correct_override` drift bugs found while checking the other 3 games
  using that mechanism — both were worse than `proof-builder` was. Both fixed
  24 September 2026.**
  - `normal-navigator:222` — the question's two given conditions (P(X<20)=0.1587,
    P(X>30)=0.0228) solved to μ≈23.33, σ≈3.33; no option was correct, and the accepted
    override answer (μ=25, σ=5) satisfied only the first condition. **Fixed
    24 September 2026:** the second threshold changed from 30 to 35, which makes
    μ=25, σ=5 exactly correct — no redesign needed. Graph draw values updated from
    `mu:22, sigma:4` to `mu:25, sigma:5`, and `shade:[20,30]` to `shade:[20,35]`, to
    match. Verified per option: only μ=25, σ=5 satisfies both conditions
    (P(X<20)=0.1587, P(X>35)=0.0228, both exact); μ=22,σ=2 and μ=24,σ=4 satisfy the
    first alone, which is what makes them good distractors. The 11-step `steps` array
    — which was the author's visible flailing and referenced the old threshold
    throughout — was replaced by the clean 4-step derivation the new numbers allow.
    **That fix was inert for a day, and finding out why turned up a third defect
    shape.** This question is `QUESTIONS[29]`, and `normal-navigator:254` reassigned
    `QUESTIONS[29] = {…}` after the array literal closed, so the question served at
    that index was a different one entirely and the repair reached no student.
    Resolved 25 September 2026 by deleting the three trailing reassignments — see the
    `QUESTIONS[n]` overwrite entry below. Confirmed on the running page that the
    repaired question is now the one actually served.
  - `normal-navigator:241` — correct value rounds to 17; it was not among the options
    (`14,15,12,16`); the accepted override answer (16) was the floor, not the nearest
    integer, and the graph drew a third, unrelated value (`mu:14`). **Fixed
    24 September 2026:** option `"12"` replaced with `"17"`, `17` made the accepted
    answer, graph draw set to `mu:17`. Drawing at 17 against a true μ of 16.55 is an
    offset of 0.09σ — not visibly wrong. The trailing step `"Rounding... closest is 16
    actually"` was corrected to `"To the nearest integer, μ = 17"`, since leaving it
    would have contradicted the accepted answer.
  - [x] **The dead `correct` fields on both questions — removed 25 September 2026.**
    They held `"μ = 22, σ = 4"` and `"14"`, disagreeing with the accepted
    `correct_override`. `handleAnswer` is the only consumer
    (`correctVal = q.correct_override || q.correct`, `normal-navigator:316`), so the
    override short-circuits and deleting them is safe; verified afterwards that the
    other 45 questions still carry `correct:` and none is left with no answer field.
  - `coordinate-geometry-dash:298` — checked, clean. The override correctly fixed a
    genuinely wrong original; only the cosmetic prose-in-steps issue remains (see
    Shape 2 below).
  - `probability-paradox` — checked, clean. No question sets `correct_override`, so
    there is nothing to drift.
- [x] **`MaffsOptions.build(correct, distractors)` built 23 September 2026** —
  `schools/assets/options.js`. Guarantees the correct answer appears exactly once, no
  two options share a key, bounded Fisher-Yates, no rejection sampling (per
  §12, "No rejection sampling"). Wired into `matrix-crunch:306`, `formula-unlocked:447` and
  `proof-builder` (3 call sites: the two identical branches at :396/:398 and the
  induction stage at :563) — **scope deliberately held to the confirmed-broken sites
  plus the one repaired alongside them, not a platform sweep.** Emits `console.warn`
  when it drops a duplicate distractor; left on deliberately as a visible canary until
  the affected banks' missing 4th distractor is filled in (see next item), to be
  silenced once that's done.
- [ ] **`matrix-crunch:171` and `formula-unlocked:295` now render 3 options, not 4.**
  `MaffsOptions.build()` correctly drops the duplicate but can't invent a replacement
  distractor. Both are one option short of a clean 4-choice question until a genuine 4th
  distractor is authored for each — a content task, not a code task.
- [x] **`normal-navigator` overwrote three of its own questions after the array
  literal closes — found and fixed 25 September 2026.** `const QUESTIONS=[…]` runs
  179–251, and then lines **254, 257 and 260** reassign `QUESTIONS[29]`, `[28]` and
  `[27]` to different question objects. The three literal questions at those indices
  are dead code that no student ever sees — including the one repaired in this entry.
  Worse, the three replacements duplicate questions that already exist further down the
  literal, so the live 47-question bank contains **two exact duplicate pairs**:
  indices 28 & 31 (`X ~ N(μ, 6²). P(X > 70) = 0.0228.`) and indices 29 & 30
  (`X ~ N(50, σ²). P(X < 44) = 0.0668.`). Since `normal-navigator:274` draws with
  `pool=shuffle([...QUESTIONS]).slice(0,MAX_Q)` (MAX_Q = 20), **a student could be asked
  the same question twice in one run.**

  **Fixed 25 September 2026 by deleting all three reassignments**, which restores the
  literal entries at 27–29 and removes both duplicate pairs as a consequence — the
  reassignments were what created them, so nothing separate had to be done about them.
  Verified on the running page: bank length still 47, no empty slots, **no duplicate
  ctx anywhere**, no question matching the old `0.1587` / `P(X > 30)` pair, and the
  repaired question is now the one actually served.

  **The comments on those three lines are why this happened, and they are worth
  reading before writing another patch like it.** They said *"Fix questions with bad
  steps"*, *"Fix combined question"* and *"Remove the messy simultaneous equations
  question and replace"*. The intent was sound — the messy simultaneous-equations
  question is exactly the one repaired above — but **it is index 29 and the patch was
  written to `QUESTIONS[27]`.** So the patch missed its target, destroyed two perfectly
  good questions instead (`Exam marks: X ~ N(65, 12²)…` at 27 and `Battery life:
  X ~ N(48, 4²)…` at 28), left the messy one untouched, and duplicated two others.
  **Patch the entry, not an index** — an index written by hand is a guess that no
  checker was watching.

**Shape 2 — duplicate object keys (not an option collision).** `scale-factor-scaling:162`
and `unit-converter:163` each had `c:`/`d:` keys written twice in the same question
object; JavaScript kept the last, so the rendered options and the correct answer were
both fine. **The original diagnosis of where the leak lived was wrong and is corrected
here.** The self-correction prose (e.g. `'V = 1.5 × 0.6 × 0.4 = 0.36 m³... wait,
1.5 × 0.6 = 0.9, × 0.4 = 0.36'`) is not carried by the duplicate `c:`/`d:` pair at all —
`showExplain` renders only `q.s`, and the prose lives in the `s:` (worked-steps) array,
which was never duplicated. Deleting the dead `c:`/`d:` pair (done, 26 Sep 2026) removed
genuinely dead code but left the leaking text rendering exactly as before. **Fixed
26 September 2026** by rewriting both `s:` arrays: `scale-factor-scaling:162` also had a
mathematically wrong intermediate step (`4 cm² × 50000² = 4 × 2.5×10⁹ cm² = 10⁹ cm²` —
the correct product is `1×10¹⁰`, not `10⁹`), corrected as part of the same edit, and now
shows the cm²→m² conversion as an explicit step rather than folding it into the final
line. Independently confirmed by a brace-aware duplicate-key scan (2 files, matching
manual triage exactly, no false positives or negatives against 32 manually-discarded
nested-object lines) — that scan is still correct about the duplicate keys, only its
conclusion about where the prose rendered from was not. **Not wired to
`MaffsOptions.build()`** — correctly excluded, since these have no runtime option
collision to dedupe.
- [x] Both instances, and the original `proof-builder` case above, read as the same
  underlying process gap: **unreviewed LLM-generated bank content shipped without a
  read-through** — the same complaint a teacher made about the escape-room prose (see
  §11.5). Worth a deliberate decision on whether bank generation needs a read-through
  pass or an automated self-correction-language lint, separately from the code fixes
  above.

**Decided 23 September 2026 (Option B): build a shared `MaffsOptions.build(correct,
distractors)` helper that dedupes on the same representation `dataset.val` comparison
already uses (§7.1), wire it into new games and the confirmed-broken sites above now,
and retrofit the other ~30 games hand-rolling this logic gradually, during down-time —
not as a platform-wide sweep.** Explicitly rejected: fixing all of them in one pass. Per
§7.1.1 and the sweep history (`96381d74`, `76514c70`, `4b3d7d3`), a shared-code change
touching many live games at once is exactly the pattern that has broken games silently
before. **Too many tasks in flight to schedule the full retrofit now — parked here as
the thing to return to in the next down-time window, not forgotten.**

**Coverage caveat, stated by Code Claude and worth keeping in view:** the collision scan
only reaches banks whose distractors live under known key names. A game storing
distractors under some other name would be invisible to it, and a game with a combined
correct+distractor options array (`probability-paradox`-style) is structurally immune to
this specific defect. The "4 collisions" count is a floor, not a guaranteed total.

## 8.3 Analytics — Final Spec Pass

- [ ] Migrate abandon tracking from `beforeunload` to `visibilitychange` (already done in analytics.js, remove legacy listeners from game files)
- [ ] Add `attempts` parameter to `question_answered` across all games
- [ ] Add `game_replayed` event (fires when PB exists on game_started)
- [ ] Add `level_selected` event to all games with level pickers
- [ ] Add `difficulty_selected` event (Tax Theft, SUVAT, Matrix Crunch)
- [x] ~~Add `filter_applied` event to portal (level pills, topic pills, search with debounce)~~ **Done 2026-09-21**, with `game_card_clicked` alongside it — see §1.3 *Portal events*. The two are useless apart: GA4 is cookieless, so a filter click and a later `game_started` cannot be joined after the fact.
- [ ] Register all 13 custom dimensions in GA4 admin

## 8.4 Completed 20 March 2026 — historical

*Kept as a record of that session. Not a current to-do list.*

- [x] Test the Claim — built and deployed (48 questions, 4 modes)
- [x] Stat Attack — built and deployed (36 scenarios, 3 levels; 120, 40 a level, since 28 Dec 2026)
- [x] Growth and Decay — built and deployed (45 scenarios, 3 levels)
- [x] Graph Sketcher — built and deployed (45 scenarios, curve drawing)
- [x] Glorious Gantt Game — built and deployed (15 scenarios, CPA + Gantt)
- [x] Split It — built and deployed (600 procedural questions, 6 modes)
- [x] Component Crusher — built and deployed (45 scenarios, vectors, closes gap)
- [x] GA4 custom events on all 60 games via mfg() dual logger
- [x] Google Sheets analytics backend deployed
- [x] Daily email report + Dashboard charts
- [x] Privacy page fully rewritten
- [x] Spec-map comprehensive overhaul — all 60 games mapped, 4 gaps identified
- [x] CLAUDE.md updated to current state
- [x] question_index added to all question_answered events

---

# 9. Leaderboard & Score Ticker

**Status: live.** Anonymous, no accounts, no PII. Disclosed in full at
/privacy/index.html (lines 177–179).

## Architecture
- Firebase Realtime Database, project `maffsgames`, europe-west1
- Shared module: `schools/assets/firebase-leaderboard.js`
  → `MaffsLeaderboard.submitScore()`, `MaffsLeaderboard.standing()`
- Writes to:
  - `leaderboards/{slug}_{level}` — score, timestamp, optional 3-letter
    initials (voluntary, non-unique, no identity guarantee)
  - `recent_scores` — feeds the ticker (which reads the latest 50 and shows the newest 20 from listed games, TICKER-LISTED); no longer
    auto-pruned by the client (30 Sep 2026: the database rules in
    `firebase/database.rules.json` refuse deletes; prune by hand, see
    `docs/firebase-rules-deploy.md`); each new
    entry also carries `levelKey` (the raw level, since 28 Sep 2026)
    alongside the human-readable `level` label
- **A status that depends on other records is computed at display time,
  never stored** (28 Sep 2026). `recent_scores` entries used to carry
  `highScore`/`weeklyBest`/`best`, computed once by `submitScore()` and
  frozen at that moment — a later higher score, or the 7-day window
  simply moving on, made an old entry's badge and "best" wrong
  indefinitely (seen live: a 7-day-old "WEEKLY BEST 10" still showing
  beside a newer, higher "HIGH SCORE 30"). `submitScore()` no longer
  writes those three fields. `MaffsLeaderboard.standing(slug, levelKey)`
  reads `leaderboards/{slug}_{level}` live and returns `{allTimeBest,
  weekBest, direction, rankable}`, cached per game+level for the page's
  lifetime; the ticker and the hub both derive their badges from it, and
  `LOWER_IS_BETTER`/`MIXED_UNRELIABLE` now live only in this module too
  (previously duplicated in `leaderboards/index.html`). Existing
  `recent_scores` entries still carry the stale fields — no migration —
  and both readers ignore them. Contract:
  `docs/next-contract-ticker-live-standing.md`.
- Gating: **completion, not a count** (since 23 Sep 2026). Every game
  calls `submitScore()` at its own natural end (pool exhausted, out of
  lives, timer up, puzzle won or lost), so reaching the call is the
  qualification. The old `MIN_QUESTIONS_FOR_LEADERBOARD = 10` gate
  rejected silently and kept thirteen games off every board — any whose
  unit is not ten-plus questions: ten never ranked at any setting, three
  not at their default or shortest one. **`submitScore()` must only be
  called at a real end**; a call mid-run would now rank a partial run.
  The one designed early end is `like-terms-collector`'s Stage 3
  "Finish here" checkpoint, which the game tells the player still counts.
- Every score not written is logged: `console.warn('MaffsLeaderboard:
  score not submitted — <reason> [game, slug, level]')`. Reasons: SDK not
  loaded, not the production host, write failed.
- Certificate thresholds: `GOLD_THRESHOLD` / `SILVER_THRESHOLD`
  (top 5% / top 10% percentile cutoffs) — unrelated to submission volume,
  no submission-count gate exists anywhere in this feature
- The percentile and tier `submitScore()` resolves follow the same ranking
  rules as `standing()`: one helper, `rankRules(gameSlug)` (direction from
  `LOWER_IS_BETTER`, rankable from `MIXED_UNRELIABLE`). A lower-is-better
  board ranks its lowest score top; an unrankable board gets percentile and
  tier null. A tie is never counted as worse. Tested by
  `scripts/test-percentile.py` (PERCENTILE-LOWER-IS-BETTER, 21 Nov 2026).
- The tier is compared in whole numbers, not on the percentile: in the top
  fraction t when (n - worse) * 100 <= round(t * 100) * n, so the best of
  exactly 20 gets gold (1 - 19/20 is 0.050000000000000044 in floating point;
  contract SOME-THINGIES step 1b, 21 Nov 2026).

## The ticker
- Location: portal homepage, `index.html:664`
  (`<div class="score-ticker" id="scoreTicker">`)
- Logic: inline `<script>`, `index.html:3557–3684`, after loading
  `firebase-leaderboard.js` for `standing()`
- Live subscription via `db.ref('recent_scores').on('value')` — not a
  one-off fetch — renders last 20 entries: initials (if given), game,
  level, score, previous best, high-score/weekly-best badges, relative
  time ("3m ago"). Auto-scrolling. Badges and "best" are recomputed live
  via `standing()` on every snapshot, never read off the stored entry
  (28 Sep 2026 — see Architecture above).
- This is one of two player-facing surfaces for score data — see
  "Leaderboard Hub Page" below for the other. See §8 backlog for
  outstanding gaps.

## Coverage
- **The hub registry is checked too (30 Sep 2026).** `scripts/check-leaderboard-coverage.js` reads
  the `GAMES` array in `leaderboards/index.html` and fails if a game that calls `submitScore()` is
  missing from it, or if a row's levels differ from the keys the game really submits under (call-site
  literals, else the roster; games whose level variable takes other keys are declared in its
  `LEVEL_OVERRIDES` with where each key comes from). Its first run found six problems: two games absent (`linear-equation-solver`, `distinctly-average`),
  `six-sevens-bruv`, and three games submitting under keys the hub never showed — `quadratic-factoriser`
  (`higher`, `formula`), `chart-interrogator` (`l4`) and `binomial-blaster` (`alevel2`; it never submits
  `level4`). All six rows corrected the same day. (`regression-rumble` was first listed as splitting
  Level 4 across `l4` and `level4`; checked in a browser, its Level 4 *button* crashes on Start, so it
  never submits `l4` at all — todo, leaderboard tidy.) **Fixed 30 Sep 2026**: both Level 4 routes
  now play and submit `level4`.
- **The hub lists exactly the listed games that submit (LEADERBOARD-PAGE, 27 Nov 2026).** The same
  check reads the roster: a game in its Unlisted or Withdrawn section, or with no roster row, is never on
  the hub, and every listed game that calls `submitScore()` is; `NOT_ON_HUB` is derived from the roster,
  no longer kept by hand. The hub's count badge is `GAMES.length`, set by the page; a typed count fails
  (the badge said "91 scoring games" while the list held 106). The withdrawn `regression-rumble`'s row
  came off (its boards are kept; it goes back on with its relisting). `constructions-lab` and
  `given-that` load firebase-leaderboard.js but never submit, so they are not on it.
- **A level is named in one place (30 Sep 2026): `MaffsLeaderboard.levelLabel(key)`** in
  `firebase-leaderboard.js`. It names every level key any game submits, old and new, from
  `LEVEL_NAMES`, plus `LEVEL_NAME_PATTERNS` for keys that are not a fixed list (`daily-YYYY-MM-DD` →
  "Daily pizza 1 Oct", no leading zero). It returns `null` for a key nothing names. `submitScore()` stores its label
  in the ticker entry. The coverage check loads the file in a bare `vm` and **fails on any submitted
  level `levelLabel()` cannot name**, and on any submitting game whose levels it cannot read. The old
  label → key lookup (`LEVEL_LABELS` / `LABEL_TO_LEVEL` / `levelKeyFromLabel()`) is **frozen
  legacy**. It is used only for ticker entries written before `levelKey` existed (28 Sep), and is
  never extended. Adding `l4:'Level 4'` to it would re-key every old "Level 4" entry to `l4`, and a
  pattern cannot be inverted. **The hub page uses `levelLabel()` too** (`levelName()` in
  `leaderboards/index.html`, falling back to the raw key for an unnamed one); its own copy is gone,
  and `levelLabel('all')` is `''` there as on the ticker. Individual games still keep their own
  in-game level-name maps (14 of them at 30 Sep 2026; todo).
- **A roster label becomes a level key in one place (30 Sep 2026): `scripts/roster-levels.json`.**
  `docs/rules/game-roster.md` names levels with display labels ("L4", "A-Level Year 2") and the
  keys cannot be derived from them. `bank_common.roster_levels()` reads the table for `check-site.py`
  and `extract-banks.py`; `check-leaderboard-coverage.js` reads the same file, which is JSON because
  it cannot import Python. **A roster label the table does not list is an error in both readers**,
  never silently dropped: that is how `A-Level Year 2` went unchecked, and how `extract-banks.py`
  never extracted log-laws' Level 3 bank. Add a new label there, and nowhere else.
- **94 of the 96 live games call `submitScore()`** (recounted 3 Oct 2026; the two that do not are
  `constructions-lab` and `given-that`, above). The 29 Sep count of 95 included `regression-rumble`,
  withdrawn on 30 Sep (its `_withdrawn.html` still calls it). On 29 Sep, 91 of the 95 submitted
  unconditionally; that split has not been recounted.
- **Pattern keys off the hub (30 Sep 2026).** `free-daily-pizza` submits **mixed-stage** practice to
  `practice-q20` / `practice-q40` (on the hub, "Practice · 20" / "Practice · 40"). Single-stage practice
  submits to no board; it goes to score history only, under `stage-s1-q20` etc., and says so on its end
  screen, because a one-stage round and a mixed round are not the same test (Jon) and each day's pizza to
  `daily-YYYY-MM-DD` ("Daily pizza 1 Oct"), one board per UK day, deliberately not on the hub. The
  coverage check declares that pattern in `OFF_HUB_LEVEL_PATTERNS`, with a sample key it still asks
  `levelLabel()` to name, so a daily key can never reach the ticker unnamed. The game shows today's
  best as a target through `standing()`, unmodified: with Firebase blocked there is simply no target.
- 2 intentionally excluded (non-scored, exploratory format):
  `constructions-lab`, `given-that`.
- 2 **held** (24 Sep 2026) for scoring direction, which is not the same as excluded: they have a
  score and they call `submitScore()`, but the call is gated off at the call
  site behind `LEADERBOARD_MODE_READY`. `estimation-golf` (stroke total) and
  `equatle` (guesses used) are **lower-is-better**, and the boards rank high
  score first — publishing would put the worst round on top and rank a
  6-guess scrape above a 2-guess win. Both reached the boards for the first
  time when the ten-question gate was removed. The gate lifts when scoring
  modes land: `docs/next-contract-leaderboard-modes.md`. Device-local score
  history is unaffected and still records.
- 1 more **held in part** (28 Sep 2026): `log-laws`. Its Laws drill submits
  as before, under the real `?level=`; its **Solve** mode is gated behind
  `LEADERBOARD_MODE_READY`, and also kept out of device-local score history,
  because today there is one board per level and Solve's scores would mix
  into the Laws drill's. Its gated call already passes mode `'solve'`, ready
  for the modes contract.
- 1 more **held** (29 Sep 2026): `distinctly-average`. It is wired exactly like
  the other session-based games (`quadratic-factoriser`, `better-value`: one board
  per level, 10 points per correct answer, `submitScore()` at the end of a run) but
  the call is gated off behind `LEADERBOARD_MODE_READY` and declared in `HELD`.
  Reason: the student picks 10, 20 or 30 questions and the board key is
  `slug_level` only, so a 30-question run (up to 300) would outrank every
  10-question run (up to 100) on one board. This is a class, not a one-game bug:
  `quadratic-factoriser`, `better-value`, `spot-the-muppet`, `expected-damage`
  and `expectation-station` all rank different session lengths together today.
  The gated call already passes the session length as a mode (`'q10'` …), ready
  for `docs/next-contract-leaderboard-modes.md`, which is the architectural fix.
  It also needs an entry in `GAME_NAMES` (`schools/assets/firebase-leaderboard.js`)
  and in the hub's `GAMES` list (`leaderboards/index.html`) when the gate lifts.
  Device-local score history is unaffected and still records.
- Coverage is enforced going forward by
  `scripts/check-leaderboard-coverage.js` — run it before shipping a
  new game; it fails if any non-excluded game lacks a `submitScore()`
  call, if a held game has lost its gate, or if a gate exists that `HELD`
  does not declare. A game that silently submits nothing is the failure
  mode it exists to prevent.

## Device-Local Score History
- Shared module: `schools/assets/score-history.js` →
  `MaffsScoreHistory.record()` / `.get()`
- Purely local — no server call, no accounts. Stores the last 10 runs
  per game+level under `localStorage` key
  `mfg_hist_v1::{slug}::{level}`, additive alongside each game's
  existing single-value "personal best" key (untouched, different
  naming per game — see §8 backlog).
- Wired into every game that calls `submitScore()` (all 94 live ones, recounted 3 Oct 2026), called
  immediately after the `submitScore()` call.

## Leaderboard Hub Page
- Live at `/leaderboards/index.html` (added 21 July 2026)
- Public side: one card per game (91), each with a level switcher.
  Per level: top 5 scores from a trailing 7-day rolling window
  (filtered by timestamp client-side, not a calendar reset) plus a
  one-line all-time-high with the date it was set. Both computed
  client-side from a single `leaderboards/{slug}_{level}` read —
  no RTDB index or rules change needed (confirmed via REST that the
  `leaderboards` root itself denies listing, so per-key reads via a
  hardcoded game→levels registry in the page are the only viable
  approach regardless). Its `LOWER_IS_BETTER`/`MIXED_UNRELIABLE` are the
  shared copy from `firebase-leaderboard.js` (28 Sep 2026); the entries
  list and all-time-high date are still computed here directly from that
  same read, deliberately not routed through `standing()` — `standing()`
  returns bare numbers only, this page also needs each entry's date and
  initials, and output here was already live, never the frozen half of
  the bug the ticker had.
- Cards lazy-load via `IntersectionObserver` so opening the page
  doesn't fire 90+ simultaneous Firebase reads at once.
- On load, a card probes all of its own levels in parallel and defaults
  to whichever one actually has data, rather than trusting the
  registry's declared level order — several games' first-listed tier
  turned out to have zero traffic while a later tier had plenty (e.g.
  `factor-race`: `year6` empty, `ks3` populated). Falls back to the
  first level if none have data yet (genuinely new game).
- "Your Scores" section: device-local only, reads
  `MaffsScoreHistory`/`localStorage` directly (no server call), only
  lists games actually played on that device.
- `higher-power` is excluded from ranking (shows a note instead) — see
  §8 backlog, "higher-power mixed-scoring-mode leaderboard key".
- Linked from a portal header badge and the site footer, which every
  page carries (§7.5.2; fixed-position, so present on the results
  screen too).
- Certificates (gold/silver percentile tiers) are explicitly out of
  scope for this page — parked, not built.

---

# 10. Contact & Links

| **Item** | **Detail** |
| --- | --- |
| Email | contact@maffsgames.co.uk |
| Feedback form | maffsgames.co.uk/feedback/ (`/schools/feedback/` redirects to it) |
| Buy Me a Coffee | buymeacoffee.com/maffsgames |
| Repository | github.com/OrthogonalMaffs/maffsgames |
| Live site | maffsgames.co.uk |

---

# 11. Escape Rooms

Narrative maths escape rooms at `/escape-rooms/`. Started 2026-08-26; reference point
**Unlock!**. **15 to 20 minutes each** — built to end a lesson, not fill one, and to be played by three or
four students round one screen. Not counted among the roster's games.

## 11.1 Current state

**This table is the only list of rooms; the hub, `escape-rooms/index.html`, shows the live ones**, one card each, and `scripts/check-canon-rooms.py` keeps the two equal (§7.5.3: no count is kept beside them). The site ships a room as its voice rewrite finishes (§11.5).

| Room | Slug | Level | Antagonist | State |
| --- | --- | --- | --- | --- |
| The Great Hamster Heist | `hamster-heist` | KS3 / GCSE | Mr Beaker (asleep) | **Live** |
| The P.E. Store Rebellion | `pe-shed-rebellion` | KS3 / GCSE | Mr Barry Lunge, "Lungey" | **Live** |
| The Prom Budget Embezzlement | `prom-budget` | GCSE / Core | Mr D Tension | **Live** |
| The Canteen Menu Hack | `canteen-hack` | KS3 / GCSE | Ms Cinnamon | **Live** (12/09) |
| The Heatwave Mutiny | `heatwave-mutiny` | KS3 / GCSE | Mr Robin Banks, the trust's energy contractor | **Live** (13/09) |
| The Rugby Mud Bath | `rugby-mud` | GCSE | Mr Mower | **Live** (15/09) |
| The Comic Caper | `comic-caper` | GCSE | Ms Fromage | **Live** (17/09) |
| The Kiln Disaster | `kiln-disaster` | GCSE | — (Mr Stephen Mudge, "Smudgey", Art, is an ally; the kiln is the clock) | **Live** (17/09) |
| The Headteacher's Car Trap | `car-trap` | GCSE / Core | Mr Strictman, the deputy head | **Live** (10/10/2026, rewritten; ★★) |
| The Rightful King | `rightful-king` | GCSE Higher | — (Mr Brian Narry, IT, is an ally; the bully is offstage and unnamed) | **Live** (10/10/2026; ★★★) |
| The Library Jam | `library-jam` | GCSE Foundation | — (Mrs Barb Phile, "Bibby", the librarian, is stern, never a villain; the clock is the fines email) | **Live** (10/10/2026; ★) |
| Roll for Initiative | `roll-for-initiative` | GCSE | Commandant Strictmane (invented; Mr Strictman cameos, never speaks). Built from Mrs Rogers's idea; she is credited | **Live** (16/10/2026; ★★) |
| Big School Begins | `big-school-begins` | Starter | — (no antagonist; Daisy Reddington, the buddy, William Trembles, the lost new boy, and Mrs Barb Phile, the librarian, are the cast) | **Live** (18/10/2026; Starter, label not stars; four locks, 20 minutes) |
| The Christmas Tree Fiasco | `christmas-tree-fiasco` | GCSE | — (no antagonist; Eric Ember, the fire safety officer, is an ally; the clock is the Christmaffs final, where the rival St Donald's goes next) | **Live** (05/11/2026; ★★) |
| Don't Melt the Wellington | `dont-melt-the-wellington` | GCSE | — (no antagonist; Mrs Whisk, Food Technology, has performance anxiety and the students look after her; the clock is the bake) | **Live** (23/12/2026; ★) |
| The IT Teacher's Vengeance | `it-vengeance` | GCSE Higher | — | Withdrawn (its URL redirects to The Rightful King) |

Two further rooms, **A (Coach Trip Hijack) and B (Tuck Shop Heist)**, are narratives only. Their locks were
rejected in the batch-one audit and have never been repaired; they need a maths pass before any art.

**The school is St Martha's Secondary throughout, and no room carries a year or a brand mark** — the
material is meant to be reused next September.

## 11.2 Structure

| Path | What it is |
| --- | --- |
| `escape-rooms/index.html` | The hub. One card per **live** room |
| `escape-rooms/<slug>/index.html` | The room page — scaffold only; all content is in `room.js` |
| `escape-rooms/<slug>/room.js` | **The room.** Narrative slots, objects, locks, variant libraries, alt text |
| `escape-rooms/<slug>/teacher.html` | Answers, hint ladder, misconceptions, timings. **Stays `noindex`** |
| `escape-rooms/assets/engine.js` | The shared game engine. Read this before changing any room |
| `escape-rooms/assets/teacher.js` | The shared teacher-page renderer |
| `escape-rooms/assets/engine.css` | Shared styling for both |
| `docs/art/<slug>-{scene,fail,win}.webp` | Three pictures a room, 1600x873 WebP q80 |

Each room: **15 minutes, three locks, 45-second penalty** per wrong setting (**one named exception: Big School Begins has four locks and 20 minutes**, Jon, 16 Oct 2026; both are data the engine already reads). Eight searchable objects —
usually six clues and two blanks (`comic-caper` has four and four); at least two blanks is enforced.

## 11.3 Rules that are load-bearing

- **`name` and `where` are escaped; everything else is not.** Object and lock `name`/`where` go through `esc()` in `engine.js`, so an HTML entity there renders literally on screen. Clues, flavour text and the narrative slots go through `fill()` and do render entities. Use real characters in `name` and `where`, entities everywhere else.
- **Object `id`s must never change.** `teacher.html` maps clues to locks by the `id` field in `room.js`.
  Rename one and the teacher page silently stops mapping that clue. Change `name`, `where` and `clue` freely.
- **No figure is written into the prose.** Every number is a `{{key.token}}` filled at run time from the
  variant drawn for that play, so clue, hints, misconception response and worked solution all move together.
  **Never hand-edit a `variants:` block** — edit `scripts/gen-escape-variants.py` and re-run it.
- **A hardcoded number in prose contradicts a drawn variant** and reads fine until it doesn't. Grep a room's
  prose for bare amounts before rewriting it.
- **Replay is a designed property.** Every lock carries a library of number sets, and a lock never draws
  the set it gave last time. **The sets are generated and checked by `scripts/gen-escape-variants.py`**,
  which admits a set only if it passes the per-set checks in `scripts/escape_set_checks.py`: exactly one
  setting solves it, the answer and the misconception can both be set and differ, the clue does not print
  the answer, and on a dial or slider the answer does not sit at the end of the travel. **CI re-checks
  every set of every live room** through the same module, in `check-escape-rooms.py` (ESCAPE-SET-CHECKS,
  11 Oct 2026), so a set edited or added by hand cannot pass unchecked; a live lock with no entry in the
  module fails the run, and the broken sets in `scripts/fixtures/escape-broken-sets.json` are planted on
  every run and must each fail. **The counts are in the CI log, not here:** the same run prints each live
  room's verified sets and their total, and each room's VALID combinations (the draws the engine can
  actually serve). **The hub quotes no totals or per-room ranges** (Jon, 17/09): the sentence went stale
  twice, and its total overstated what is served. Do not put a figure back, here or on the hub. Nor may it
  claim no two groups get the same room — devices draw independently, so in the room with the fewest
  VALID draws, two groups in one class have a real chance of matching.
- **Rooms are drawn jointly; no two locks may collide.** A draw is VALID when no clue figure appears in two
  locks' clues, no answer appears in another lock's clues, no answer equals another lock's misconception,
  and no two locks share an answer. Clue figures include numerals typed into clue text. The first two rules
  ignore figures of 2 or less. `engine.js` serves only VALID draws and `check-escape-rooms.py` fails a room
  with fewer than 20; the two implement the same rules and change together.
- **An optional student-facing label, in place of the stars (STARTER-LABEL, 17 Oct 2026; Jon's ruling, 16 Oct 2026).** A room may carry two top-level fields in `room.js`: `label` (e.g. `'Starter'`, the SR-11 name for the Year 6 level) and `labelFor` (`'Year 6 and new Year 7'`). Where a room has `label`, every student surface (the start screen, the hub and front-page card) shows the label chip `<span class="rating" data-label="starter">` (hidden visible text "Starter", screen-reader text "Level: Starter") instead of the stars, and carries no `data-stars`; the **teacher page** shows the label, "for <labelFor>" and the derived stars chip ("Starter, for Year 6 and new Year 7 · ★ Warm-up · grades 1–3"; the teacher page is outside SR-11). `rating()` and the bands are unchanged: the derived rating still appears on the teacher page. **A Starter room is listed before every starred room** (STARTER-FIRST, 18 Oct 2026; Jon): the hub and front page run Starter, then ★, ★★, ★★★, and `check-escape-rooms.py` holds them to it; a label other than Starter has no rank and fails the check until Jon rules. A room without `label` renders byte-identically to before. `rating.js` `html(r, room)` draws it; `check-escape-rooms.py` holds a labelled room's card to the label chip (and an unlabelled room's to the stars), with both directions planted on every run; `test-escape-rating.py` plays the labelled case in Chromium. First user: Big School Begins (live, 18 Oct 2026).
- **Difficulty: one to three stars, derived from the hardest lock (ESCAPE-DIFFICULTY, 10 Oct 2026; Jon's
  scheme, 9 Oct).** Every lock carries `grade: N`, the GCSE grade (1-9) at which its skill is typically
  secure. A room's rating is its hardest lock's band: **★ Warm-up, grades 1–3; ★★ Core, grades 4–5; ★★★
  Challenge, grades 6–9.** It is shown on four surfaces: the start screen and the teacher page draw it at
  run time with `escape-rooms/assets/rating.js` (`MaffsEscapeRating.rating(ROOM)`, the one place the bands
  live in the browser); the hub and front-page cards are static HTML carrying `data-stars`. The stars are
  `aria-hidden`; a screen reader hears "Difficulty: 2 of 3, Core, grades 4–5" (`.sr-only`), and the star
  count, not colour, carries the rating. **"Suits a top set" appears on ★★★ teacher pages only**, never on a
  card or a student-facing screen. They replace the old level labels: `levelLabel` is gone from the live
  rooms; `level` stays because analytics send it. **The CI rule:** `check-escape-rooms.py` (now in CI, a
  content verifier on any change under `escape-rooms/` or to `index.html`) fails a live room's lock with no
  grade, any card on either page that disagrees with the derived rating, a live room with no card, bands in
  rating.js that differ from its own, and hub cards out of rating order (the hub says "Ordered easiest to
  hardest"); on every run it plants a ★ on Rugby Mud's hub card, a missing grade and a star key naming the
  wrong grades, and fails if any goes uncaught. `scripts/test-escape-rating.py` holds the start screen and
  teacher page to the hub card in Chromium. **Each room's rating is not listed here:** it is derived from its
  locks' `grade` fields, recorded as `data-stars` on its hub and front-page cards, and printed for every live
  room in `check-escape-rooms.py`'s CI log. **A new room adds `grade` to every lock before release**; The
  Rightful King and The Library Jam came out as Jon ruled on 9 Oct.
- **Keypad display format (COORD-KEYPAD, 17 Oct 2026).** A `digits: 2` keypad may add `format: 'coordinates'`: the display reads `( – , – )`, `( 3 , – )`, `( 3 , 7 )` and the teacher page shows the answer as `(x, y)`; the typed value, Set and the check are still the two digits, the typed fallback also takes `(3, 7)`, and a keypad without `format` is unchanged. First user: Big School Begins' lock A.
- **Keypads: fixed length, or up to N digits (KEYPAD-VARIABLE, 10 Oct 2026).** `digits: N` takes exactly N
  digits, empty slots shown (60 is entered as 060), and Set with too few says "Not enough digits." at no
  cost. `maxDigits: N` instead is **"up to N digits, Set to submit"**: the display shows only what has
  been typed (no empty slots), Set submits 1 to N digits and does nothing with none, and a leading zero is
  never kept. The typed fallback follows the same rule (`upTo()` in `engine.js`). Use it where a lock's
  answers vary in length: N fixed slots steer students to N digits, and too few slots cut a wrong answer
  down to a right one (5400 on two digits reads as 54). The misconception must fit too, so a four-digit
  misconception needs `maxDigits: 4`; `check-escape-rooms.py` fails a maxDigits lock whose answer or
  misconception cannot be set. It was built for The Rightful King's passcode and The Library Jam's fines
  lock, the first `maxDigits` locks; which mode each keypad lock uses is set in its room's `room.js`
  (`instrument`), not listed here. Tested by `scripts/test-escape-keypad.py`.
- **The dial's scale and its phone rule (DIAL-SCALE, 24 Oct 2026).** `dialSVG()` draws every dial's ticks and numbers
  from the instrument's own `min`/`max`/`step`/`sweep`, at `dialAngle(ins, value)`, so a value sits exactly on its
  tick; the dead quarter of a 270-degree dial is blank, and a full-circle (`sweep: 360`) dial draws its top tick
  once and labels it "min/max" ("0/360"). Minor ticks fall on multiples of an interval `t` that is a multiple of the
  step (anchored at zero, so 0-100 ticks at 0, 5, 10 ...; the two ends always get a tick, which is how 1-100 and
  1-60 dials work): the first of 1, 2, 5, 10, 20, 25, 50 ... steps that gives 8 to 40 ticks. Labels fall on the
  smallest nice major interval (a multiple of `t`) that gives 4 to 11 labels no closer than 24 degrees of dial; min
  and max are always labelled. Numbers are 11 px as rendered, in the page font, drawn above the needle, with the
  unit left to the readout. **No room needs to do anything:** a new dial's range gets its scale automatically.
  Phone: when a lock is picked at 860 px wide or less, `showLockPanel()` scrolls its panel to just under the sticky
  clock (or, if the instrument would still fall below the fold, the brief's start), and lock art is capped at 30% of
  the screen height (`#lockPanel .artframe`, 1600x873 box, `object-fit: cover`). Tested by
  `scripts/test-escape-dial.py`. **Degree dials (DIAL-MAPPING, 24 Oct 2026):** a
  `sweep: 360` dial whose unit is "°" points at its true angle (angle = value, 0 at the top, clockwise; the scale's
  ticks and labels sit at the same angles, the wedge runs from 0° to the value, and a full 360° wedge is a full
  circle), and a drag is clamped to min..max, so pressing below the minimum sets the minimum; Big School Begins'
  0-360 compass and Pe Shed Rebellion's sprinkler arc (10-360) are the two, and a `sweep: 360` dial in any other unit
  keeps the fraction-of-range mapping (none exists). **Dead quarter:** a drag on a 270-degree dial's dead quarter
  sets whichever end is nearer by angle (below the 7 o'clock minimum sets the minimum, past 5 o'clock the maximum);
  slider, keyboard and typed values, and every drag inside the live range, are unchanged.
- **`wrongLines`** — a room's escalating wrong-entry lines, `{head, body}` objects, indexed by
  `st.wrongs - 1` and clamped so the last repeats. A room without the array gets the original fixed string.
  A misconception hit consumes an index without printing a line, which is intended.
- **`teacherNotes`** (HOME-NIGHT 2, 28 Dec 2026) — an optional array of plain sentences a room wants its teacher page to say; `teacher.js` shows them once, under the banner, as "Good to know". First user: The Kiln Disaster (the teacher's name for Smudgey, and why a group making only the named mistakes sees fewer of his wrong-entry lines).
- **`misses`** (COMPASS-ROSE, 3 Dec 2026) — a lock or variant may name further misconceptions beside `miss`, a list of `{value, title, says}`: a wrong setting equal to one gets that line as `near` feedback, with the same penalty, wrong count and `question_answered`; `miss` is matched first, then the first listed, and the draw rules count the values as misconceptions. A lock without it is unchanged. First user: Big School Begins' compass lock (the bearing of the next stop).
- **Instrument art is dropped set-wide.** Three pictures a room, not six; the engine draws the live control
  and emits no `<img>` at all where a lock has no `art`.
- **The failure picture is not optional** — it is the timeout screen, and on any lock with `missArt: true`
  it also fires on that lock's named misconception. A room has exactly one failure picture; per-lock
  misconception pictures were considered for `heatwave-mutiny` and **cancelled**, not deferred.
- **The teacher page only mentions the mid-game failure picture when a lock sets `missArt`** — `teacher.js`
  derives it from room data.
- **The teacher page follows the live game.** The room mirrors its draw into `localStorage` under
  `mfg_escape_vars_<slug>`; the teacher page reads it and re-renders on the `storage` event.
- **Set codes (SET-CODES, 22 Oct 2026).** A lock with two or more sets shows the drawn set as a letter, "Set C",
  as quiet text at the top of its lock panel, open or not (derived from `st.vars` at render, so `SAVE_V` and
  the save shape are unchanged). The letters are `A B C D E F G H J K` (no I, which reads as 1; no digits, so a
  code is never a clue figure), index 0 = A, so a library holds at most ten sets. They live once, in
  `rating.js` (`MaffsEscapeRating.setCode`, `SET_CODES`), which every room's `index.html` and `teacher.html`
  already load; neither page computes a code any other way. The teacher page lists every set of a lock under
  its letter in the first column of the library table. **With no live game on the device the teacher page never
  shows a single set's answer as the answer:** the "The locks" cells read "By set, see below", the heading
  "answer depends on the set", and the worked solution and hints are labelled "Worked for Set A, as an
  example"; the banner tells the teacher to ask each group for its letter. With a live game the in-play set's
  answers show as before, with the letter beside each ("14 (Set C)"). Tested by
  `scripts/test-escape-setcodes.py` (every set of every lock forced in Chromium; the teacher's answer for its
  letter must open the lock).
- **Premise copy lives in three places**: the room's own `index.html` (meta, og:, Twitter), its card on
  `escape-rooms/index.html`, and its card in the front-page band in `index.html`. All three go stale silently.

## 11.4 Scripts

| Script | What it does |
| --- | --- |
| `scripts/check-escape-rooms.py` | The gate, in CI since ESCAPE-DIFFICULTY (10 Oct 2026; before that it ran only by hand). Every room against the audited bank (every `lock-bank-batch*.txt`) and `variants.json`; **every set of every live room re-checked through `escape_set_checks.py`** (ESCAPE-SET-CHECKS, 11 Oct 2026), each failure named by room, lock, set and check, and a live lock with no entry there fails; all tokens resolve; VALID draw count per room (fails under 20; an invalid variant 0 only warns); `maxDigits` answers and misconceptions settable; art present; difficulty stars on every card and the star key. Planted on every run: the rating, grade and star-key faults, and the broken sets in `scripts/fixtures/escape-broken-sets.json`. Prints each live room's verified sets and the total, ratings and VALID counts. Run before shipping |
| `scripts/test-escape-rating.py` | The start screen and teacher page show the hub card's rating; "Suits a top set" on ★★★ teacher pages only; no sideways scroll at 320 px but the teacher pages' known table overflow |
| `scripts/escape_set_checks.py` | The per-set checks, one copy: exactly one setting solves the set, answer and misconception settable and different, the answer not printed in its clue, off the end of a dial's or slider's travel; each lock's instrument, clue figures and solver (`LOCKS`), and the checks for locks set on two instruments (a pair as the answer). Imported by the generator and the gate. **A new lock adds its entry here first** |
| `scripts/gen-escape-variants.py` | Searches for each lock's sets, admits only those `escape_set_checks.py` passes and that keep the library spread; writes `variants.json` and fills each `room.js` in the checkout it runs in. Regenerating an unchanged library is byte-identical |
| `scripts/test-escape-keypad.py` | The keypad's maxDigits mode on a fixture lock (5,4,Set opens; 5,4,0,0,Set is the misconception; no empty slots), a fixed keypad unchanged, the old rule planted |
| `scripts/test-escape-dial.py` | Every live room's dials: ticks on their values, labels with min and max, no overlap, drag sets the labelled value, no tick in the dead quarter; every lock's instrument on screen at 390x844; four plants |
| `scripts/check-lock-bank.py` | Rejects a lock with more than one settable answer |
| `scripts/strip-gen-watermark.py` | Removes the generator's sparkle and reframes to 1600x873. **Run on every image** — it is a no-op on a clean one |
| `scripts/serve-stubbed.py` | Serve the site locally with analytics stubbed. **Escape rooms load analytics too** — never render-test against the live endpoint |

## 11.5 The voice rewrite — the live work

A teacher found `/escape-rooms/` through the feedback form on 2026-09-08 and said the prose is visibly
AI-written and the rooms are unusable in class. **They were right, and the diagnosis is precise: the maths
and the puzzles are sound, the prose had no author behind it.** The rewrite takes one room at a time, each
around a named antagonist **drawn out of Jon in an interview rather than invented for him** (or, from The
Kiln Disaster on, an ally and a clock instead, §11.1). Which rooms are live or withdrawn is the table in §11.1,
the only per-room status table; the working doc holds rewrite notes only, not a count here.

- **Binding contract:** `docs/escape-room-voice-contract.md`
- **Running state, per-room rewrite notes (status lives in §11.1) and the gotchas:** `docs/escape-room-voice-rewrite.md` — **read this
  first**
- **Reference implementation:** `escape-rooms/hamster-heist/room.js`
- **Art prompts and what went wrong:** `docs/escape-room-image-prompts.md`

**One room per session. Jon reviews every draft before a file is touched.** Expect the premise to move, not
just the wording — it has in every rewritten room so far. Two rules came out of that: **one enforceable failure
per room, able to reach the students during play**, and **a character who is not present can be the
standard, never the threat**. Characters may recur offstage but each speaks only in their own room.

**Releasing a room is part of finishing it**: write its real `index.html` and `teacher.html`, add its card
to the hub and the front-page band, add its `<url>` to `sitemap.xml`, and bump the room counts. The hub has no
sets/combinations figure to recompute. §5c of the working doc lists the files.

**A withdrawn room is not deleted.** The rooms have been indexed since 2026-09-01, and an indexed path is
not traded for tidiness while the domain is still earning trust, so a withdrawn room keeps its URL as a
`noindex` page (The IT Teacher's Vengeance's now redirects to The Rightful King, §11.1); a rewritten room
goes back on its own URL, as Car Trap did. `room.js`, the teacher data and all art are untouched.

## 11.6 Art

Hand-drawn cartoon, visible ink linework of uneven weight, flat colour with limited cel shading, muted
desaturated palette, one dominant light source. **Empty rooms, no people, no lettering** — figures are
where generation fails and an empty room carries no text to garble. House frame **1600x873 WebP q80**.

**Every PNG downloaded from the generator since September 2026 carries a four-pointed sparkle in the
bottom-right, and the detector has a false-negative mode** — a soft, low-contrast stamp loses its points
under thresholding and is rejected for not being star-shaped. **Look at the corner yourself.** Do not loosen
the thresholds; an earlier version flagged 30 of 53 clean images. Marks on plain ground take `--at X,Y`;
marks on an edge or a line must be cropped out, because the fill smears. **JPG downloads carry no mark at
all — ask for JPGs.**

---

# 12. Engineering reference (moved from CLAUDE.md, 8 Oct 2026, contract CTX)

## PACKS-CANON (Jon, 5 Oct and 3 Nov 2026)

The reason for §7.1's wording. Jon decided on 5 Oct 2026, and resumed on 3 Nov 2026, to sell printable group-race packs of escape rooms through a teacher resource marketplace (Tes first). The old line, "Free forever — no subscription, no freemium, no ads", forbade it. What stays free is everything a student plays, online, identical to any pack; a pack is an offline convenience for teachers, sold off the site first, and nothing paid is sold or linked from maffsgames.co.uk without Jon's approval. The pilot is The Kiln Disaster, 7 sets (§8.2). "No freemium" stays (Amendment 1, Jon, 4 Nov 2026): nothing on the site is held back for anyone who pays, so the About page, AGENTS.md and Project Claude's rules agree with this wording as they stand.

## DASHBOARD-METRICS (Jon, 3 Nov 2026)

The reason for §1.4's measures. The dashboard ranked every game by accuracy (minimum 5 answers) and named its hardest questions by round position. An escape room logs `correct` once per lock opened and every wrong try, so a room that is escaped scored about 25-35%; Trig Wars logs a hit as correct. Both filled the bottom of the accuracy table with nothing wrong (Project Claude checked Rugby Mud's and The Rightful King's answers). Round position names no question, because games shuffle; `question_id` does (QUESTION-ID, #649). Five answers let one student top the table, so the minimum is 30 (10 attempts for a question). The fix sits at the class, not the row: each game's kind is in its one metadata record, never a list of slugs in the script. `data/` is not published (§7.7), so Jon chose to read games.json from GitHub rather than publish it (Amendment 2). Wrong answers before 29 Sep 2026 ~20:00 UTC were stored blank by the old `x || ''`, so any figure that ignores blanks would read 100% for that era.

## UPDATES-NOVEMBER (Jon, 3 Nov 2026)

/updates/ ended at October although eight user-visible changes went live on 1–3 November. Entries depended on someone remembering after merge. Every PR that changes what a student or teacher sees now adds its own dated line in plain words in the same PR; internal work needs no entry. AGENTS.md carries the cross-lane rule. November uses Jon's approved wording. Its quoted dash example documents the fault; check-dash-minus.py excludes updates/, so Amendment 1 confirms no exception or checker change is needed.

## UPDATES-MONTHS (Jon, 1 Dec 2026)

/updates/ is one section a month, newest first. On 1 Dec 2026 the first two December lines (#956 and #957) were put at the top of November's list: there was no December section, their contracts said "at the top of the list", and nothing checked an entry's date against its month. `scripts/check-updates-months.py` (the Gate's site-wide checks) now fails a dated entry outside its month's section and says to create the section at the top when it is missing; it also holds the sections, and each list's dated entries, newest first. AGENTS.md carries the rule. A new month's intro paragraph is Jon's.

## NEW-AND-UPDATED (Jon, 3 Nov 2026)

The homepage's hand-placed "New for 2026/27" list drifted from the dated badge metadata: its 18 cards
omitted later releases and its note aged. Building "New and updated" in applyBadges() removes that second
source: the same date window selects one copy of each game's first card, newest first, with New before
Updated and title A-Z for ties. Jon capped the section at 12; no live badges hides it. The filter and phone
compact controls retain their behaviour. The section-click label changes from new-2026-27 to new-and-updated.

## LOOK-STAGE: approval before listing (Jon, 2 Nov 2026)

Six games built from the same template on 27 Oct had placeholder artwork. Who Ate All the Pies? was
listed on 30 Oct because the pipeline checked correctness and play-testing but had no visual approval
stage. Approval now lives in each roster Description, preserving the existing columns and their readers.
`scripts/check-look-signoff.py` requires it in every listed section. Jon retrospectively approved all
games listed before 2 Nov except Pies by commissioning LOOK-STAGE; they record “pre-2 Nov, grandfathered”.
Pies alone starts on `scripts/look-signoff-warn.json` until Jon signs off its PIES-LOOK artwork. The list
only shrinks: additions (including restoration after removal) fail, and approved or unlisted entries must
be removed. New listings without approval fail. This applies §7.8.4 without blocking existing listings.
The list emptied when Jon signed off Pies's look (3 Nov 2026) and was left in place, empty, until it and the check's warn code
were deleted on 9 Dec 2026 (contract WARN-LISTS); every listed game now needs its sign-off, with no warn path.

## RULEBOOK rationale and retired procedures (2 Nov 2026)

### PIES-SIGNOFF-AND-PRIMARY-FF (Jon, 3 Nov 2026)

Agents load AGENTS.md from the primary checkout before creating a task worktree. Forbidding pulls into
the primary left that checkout at its clone date: Codex loaded Saturday's rules on 1 and 2 Nov and stopped
twice on the retired lane-notes file. The cloud lane encountered the same stale-rulebook class on 3 Nov
when /clear retained its original clone (CLOUD-LEAN). The primary remains unedited, but is fast-forwarded
before every agent session with `git -C ~/maffsgames pull --ff-only`; a non-fast-forward stops. Task work
still belongs in a new worktree, and existing task branches are never pulled or merged into.

The operational home is AGENTS.md; topic-specific instructions live under docs/rules/ and are selected by its trigger table. This reference records why and what changed, rather than giving alternative operational instructions.

### Why consolidate and limit startup files

AGENTS.md, CLAUDE.md and the workflow each held copies of mechanics, allowing them to drift. CLAUDE.md grew from 12,246 to 20,480 bytes between 8 and 30 Oct, about 350 bytes per day, much of it explanation and incident history. The 300-byte entry rule keeps loaded instructions focused; reasons and history belong here in the same PR. An area rule moves only when a reader can unambiguously determine its trigger. Generic safety, background launch, check output, contract scope and cross-lane ownership remain loaded because any task can need them.

Changing agents should not produce a second branch, discarded work or a new prefix. The takeover rule records the identity and exact git state needed to check a handover before reusing its worktree. The task Record line gives Jon comparable observations for Codex and Claude Code without estimating usage or adding a tracking system. Wall time ends at review hand-off or STOP, excluding merge time.

For the Task record, hand-off is the stop at Gate green for review or the STOP IF report; merge time is excluded. Usage is recorded only when the agent's own interface reports it reliably, otherwise n/a; it is never estimated. The single line is the entire process.

The previous home handover used bold entry starts; the archiver recognises only level-two headings. Converting those opening lines allows oldest-entry archiving while retaining their order and text outside headings. Both lanes now use one dated format.

### WSL retirement and current environment

The old Windows paths, sandbox approvals, launcher/wrapper arrangements, folder locks and local timing exception do not describe distro maffs. The task now runs in WSL with its active venv and authorised git writes. Git identity was set with Jon's authorisation during GT-EXPLAIN. The current cleanup script can run from a temporary copy, avoiding an outdated primary checkout and keeping cleanup outside the worktree being removed.

Amendment 1 (Project Claude review, Jon, 2 Nov) replaces machine-local coordination with cross-lane facts in the writing lane's handover Queue. Cloud cannot read WSL's filesystem, whereas both agents already read both tracked handovers. The Queue is the preamble before the first level-two entry, outside the archiver's movable sections. The temporary WSL notes file was deleted; no active instruction depends on it.

The same review found that skipping the planner's brief left Codex without its platform principles; canon §0 gives mission and priorities but not that list. AGENTS.md now includes those bullets verbatim so every implementing agent loads them. The planner's source is unchanged. Task-specific concurrency state stays in the handover Queue rather than the rulebook.

The context checker on main measures AGENTS.md as well as CLAUDE.md and both handovers, warning above 18 * 1024 bytes and failing above 20 * 1024. A handover that can be archived warns instead; main's job runs --fix and moves oldest level-two sections until 17 * 1024 bytes, preserving the newest. A handover with too much unmovable text still fails. Todo's separate cap is 150 * 1024, without the 18 KiB band; canon is reported, uncapped.

### Rulings applied

Corrections arrive as numbered amendments to an in-flight contract (Jon, 30 Oct), superseding the former complete-pastes-only sentence. Jon's 2 Nov bounded-fix ruling replaces both the one-pass prohibition and the workflow's unlimited within-scope fix wording: understood failures caused by this change may be fixed within the contract, with a stop after a second unsuccessful fix. Other unexpected events still stop.

Jon's 2 Nov answer-lock clarification preserves the existing meaning: exempt() in scripts/check-answer-lock.py computes the intersection of claims and roster-Unlisted games. Cloud handover wording lacks the Unlisted qualification; RULEBOOK leaves that protected file for cloud to correct.

### Existing explanations relocated from loaded files

Heavy local checks once ran together and six answer-lock parts failed UNPLAYABLE; the two-queue rule avoids that contention. Shared-file-only heavy selections remain checked in CI, with their selecting files reported. A previous missing pre-push run cost three CI runs on 7 Oct.

An unfiltered merge-helper exit status matters: on 25 Oct piping through grep MERGED hid a REFUSED line. Background servers outlived sessions for four days before the 14 Oct process registry; the registry lets cleanup stop registered processes and their children, reporting unregistered worktree processes without killing them. Harness-owned background sessions still use their own controls.

The first WSL commit attempt lacked identity; Jon supplied Vector52F and the GitHub noreply email and authorised global configuration for this dedicated user. Initial WSL GitHub writes returned 403 despite account permissions; retry succeeded without changing credentials. Permissions alone do not prove token write scope.

Answer-counts observations from 13 runs on 24–28 Oct showed slots 2–6 hours late and some skipped; Jon accepted GitHub throttling on 28 Oct. The accepted operational rule is in docs/rules/scripts.md.

Claude Code's documented relative @path import resolves from the importing file; @AGENTS.md outside code spans imports the shared rulebook. Confirmed 2 Nov 2026 at https://code.claude.com/docs/en/memory#import-additional-files. Claude Code's cloud-side load test follows merge.

### Retired Windows text (verbatim history, not current instructions)

The following source passages are retained exactly as historical evidence. The workflow's former Git safety appendix includes proposed fixes and options that were never current WSL rules.

**Byte-compared files need a `.gitattributes` line (GITATTR-BYTES, 10 Oct 2026):** Windows checks text out as
CRLF (core.autocrlf), so a check that hashes or sizes a tracked file must have its path pinned there
(`-text` or `eol=lf`), or it fails only on Windows. Covered: `scripts/fonts/**`, CLAUDE.md, both handovers, todo.md.

Node is not
installed on the Windows machine; Python is the way to serve this repo there.

## Git safety

**Interim, until the launcher and git wrapper exist (Jon, 30 Oct 2026):** Jon creates each Codex worktree from a normal terminal; Codex's git add, commit and push run on approval prompts that Jon checks name the task's worktree; Jon runs end-task.py outside Codex (from a temporary copy of origin/main's script) after closing Codex, because the sandbox cannot write git metadata and a running Codex session locks its folder.

The rules here already exist in `CLAUDE.md`; this section explains how they fit together and what changes for
Codex. Where `CLAUDE.md` and this section differ, `CLAUDE.md` wins and this section is fixed.

## 1. The layout (from the checkout audit, 29 Oct 2026)

- **One primary checkout:** `E:\jon\maffsgames-new-clone`. Every lane uses it. Nobody works in it directly.
- **One worktree per task**, a sibling folder (`E:\jon\mg-<task>`), on a branch made from `origin/main`.
- **Not part of the layout:** `E:\jon\maffsgames` (clone of the archived private repo) and `E:\jon\maffsgames-c1`
  (not a repo: runbook, patches, `old-pages.json`). No agent works in either. Jon decides their fate once they are
  confirmed to hold nothing unique.

## 2. Start of task

From the primary (shell-neutral; these work in PowerShell, Git Bash and WSL):

```
git -C E:\jon\maffsgames-new-clone fetch
git -C E:\jon\maffsgames-new-clone worktree add -b codex/<task> E:\jon\mg-<task> origin/main
```

Then work only inside `E:\jon\mg-<task>`. Never `pull` or `merge` into the primary or an existing branch: on
11 Oct 2026 that fast-forwarded the wrong branch (`CLAUDE.md`, ESCAPE-SET-CHECKS).

**The tree is not yours.** Before the first edit, `git status --porcelain` in the worktree must be empty. If it
is not, something else wrote there: stop.

## 3. During the task

- Edit only files EXACT CHANGE names. A file outside it is a STOP IF, even if the change looks harmless.
- Background processes only through `python scripts/bg.py -- <command>`. Orphaned servers have blocked worktree
  removal before (`CLAUDE.md`, 14 Oct).
- Before pushing: `python scripts/check-changed.py`.
- Never: `git reset --hard`, `git clean`, `git stash` in a worktree you did not create, `git push --force`,
  `git branch -D`, `gh pr merge`, the merge button, a raw API merge, `--override` without Jon's ruling in writing.

## 4. End of task

```
python scripts/merge-pr.py <pr-number>        # from the worktree; refuses unless Gate and main are green
python scripts/end-task.py <branch>            # from the primary; removes worktree and local branch only if safe
```

`end-task.py` refuses (and deletes nothing) if the PR is not merged, the local tip is not the PR's head, or the
worktree is dirty. **A refusal is reported in the handover with its reason, never worked around by hand.**

It first copies data/audit/ and dist-packs/ to ~/maffs-kept/<date>-<branch>/ and names the folder in its output; a failed copy deletes nothing.

## 5. Known gaps (to fix after the freeze, Mon 2 Nov)

The 29 Oct audit found 20 worktrees: 10 idle on merged branches, 5 detached, plus 5 empty folders that are no
longer repos. That is one shared step failing, not twenty separate mistakes.

**Root cause found (cleanup run, 29 Oct):** `CLAUDE.md` says to run `end-task.py` "from the primary checkout", but
the primary is never updated (by rule: no pulls into it) and sits on `main` at `a5ee5c2f`, 11 Oct — the day
before `end-task.py` was written. The documented command has never existed where the rule says to run it. Proposed
fix: run the current script from `origin/main` without touching the primary, e.g.
`git -C E:\jon\maffsgames-new-clone show origin/main:scripts/end-task.py > %TEMP%\end-task.py`, then
`python %TEMP%\end-task.py <branch>` with the primary as working directory (the script is already designed to run
from a temporary copy). Same pattern for any script "run from the primary".

| Gap | Evidence | Fix at |
|---|---|---|
| `end-task.py` absent from the primary | Primary at `a5ee5c2f` (11 Oct); script dates from 12 Oct | `CLAUDE.md` rule: run from `origin/main` via a temporary copy |
| Orphan processes lock worktree folders | 29 Oct, Resource Monitor: a bash + python pair held each of mg-footer, mg-launch, mg-scroll and mg-tall. All came from one Claude Code session (27 Oct 19:27 to 28 Oct 00:24), started with a raw `&` or `nohup`, not through `bg.py`. The build lane's live worktree had `nohup.exe` running on 29 Oct. | Enforce at the tool level: block a raw `&` or `nohup` in agent shell commands unless the command goes through `bg.py`. A written rule alone has demonstrably failed. |
| `end-task.py` cannot see those processes | The server's command line was `scripts/serve-stubbed.py 8772`, with no worktree path in it. Only its working folder pointed at the worktree. | `end-task.py`: find processes by their working folder, not just their command line |
| Local servers that bypass the stubs | Two of the orphans were plain `python -m http.server`, not `serve-stubbed.py` | Check whether local plays from a plain server reach the real Sheets or Firebase backends. If they do, block it and assess the data. |
| Branch left behind when the folder cannot be deleted | mg-footer, mg-launch, mg-scroll: git emptied and unregistered the worktree, then "Permission denied" on the folder; branch not deleted | `end-task.py`: once git has unregistered the worktree, still delete the branch; report the folder as held |
| Worktrees left after merge | 10 idle on merged branches | Cause from the "Cleanup run 29 Oct" refusal reasons, then the shared layer: `end-task.py` or where it is called |
| Detached worktrees cannot be removed by `end-task.py` (it works by branch name) | 5 detached | `end-task.py`: a mode for a detached worktree whose HEAD is on `origin/main` or on a merged PR's head |
| Empty folders after removal | 5 empty, unregistered | Likely Windows file locks (`CLAUDE.md` line 158); `end-task.py` to report a folder it could not delete |

**This is a prerequisite for Codex.** A third agent on a broken cleanup step multiplies the folders.

## 6. Parallel work

- **Two lanes at a time** (lane plan rule 1). Codex takes a lane's slot; it does not add one.
- **Shared files: one lane, nothing else running** (the deferred shared-file list). A Shared-tier contract says so
  in its STOP IF.
- **Cross-lane facts go in `E:\jon\lanes\notes.md`** — "fetch main", merges others need, flakes. Read before each
  item.
- **What worktrees do not isolate:** the Firebase database, the Google Sheets endpoint, GA4, local ports used by
  stub servers, and GitHub Actions minutes. CI stubs the first three; local test servers must use the stubs
  (`serve-stubbed.py`). Two lanes starting stub servers on the same port collide: use `bg.py`, which records the
  PID, and let the server pick a free port where the script supports it.

## 7. Recovery

**Interrupted task** (terminal closed, session lost):

```
git -C E:\jon\mg-<task> status --porcelain
git -C E:\jon\mg-<task> log --oneline origin/main..HEAD
gh api "repos/OrthogonalMaffs/maffsgames/pulls?state=all&head=OrthogonalMaffs:<branch>"
```

Write what these show into the lane handover before doing anything else. Then: if the PR merged, finish with
`end-task.py`; if open and green, resume at merge; if no PR, resume at check-changed and push; if the worktree
is dirty with changes nobody can explain, stop and ask.

**Reverting a merged change:** a new branch from `origin/main`, `git revert <merge-sha>`, a PR, the Gate,
`merge-pr.py`. Never rewrite `main`.

## 8. What changes for Codex (pilot check 3)

Codex's `workspace-write` sandbox limits writes to the folder it starts in. Two consequences, **both untested**:

- **Creating a worktree** writes a sibling folder and the primary's `.git\worktrees\` — both outside a worktree.
- **Committing from a linked worktree** writes objects and refs into the primary's `.git` — outside the worktree.

Options, to choose from the pilot's evidence:

1. Jon (or the implementer's first approved command) creates the worktree; Codex starts **inside** it; commits and
   pushes run with approval (`--ask-for-approval on-request`). Most contained; more prompts.
2. Codex starts in `E:\jon` with `workspace-write`, so every worktree and the primary are inside its workspace.
   Fewer prompts; the sandbox no longer protects other lanes' worktrees — the instructions do.
3. Add the primary's `.git` as an extra writable root, if the installed Codex supports it. To be verified in the
   docs for the installed version before relying on it.

**Not an option:** `danger-full-access` as routine.


### Retired Windows timing exception (verbatim handover evidence)

**ENCODING (30 Oct 2026, Shared, home, Codex):** branch `codex/encoding-rule`. Exact rule added once in AGENTS.md, with pointers from CLAUDE.md and the workflow failure table; no scripts, profiles or config changed. UTF-8 exact-insertion and four-file scope checks PASS; context size PASS (CLAUDE.md exactly 20,480 bytes). Complete `python -X utf8 scripts/check-changed.py`: 40/41 passed in 308 s, exit 1; only failure was Windows timing selftest (three assertions, then missing temporary ci-timing/timing.txt); seven standard checks deferred to CI. Project Claude's standing ruling (30 Oct 20:30) applies: no timing-gate input changed, proceed to PR; Linux CI Gate is the authority, stop on any CI timing failure. Awaiting Gate and Shared review; no merge or cleanup authorised. Optional PYTHONUTF8=1 proposed for Jon only, not applied.



These sections were in `CLAUDE.md`, which loads into every session, and existed nowhere else. They moved here
verbatim (contract CTX: a rule that exists nowhere else moves into canon, listed in its PR). Their own words
still say "this file", "above" or "below" where they meant CLAUDE.md.

## Does it actually run? — `scripts/check-site.py`

```
python scripts/check-site.py            # tiers 1 + 2, local stub server
python scripts/check-site.py --tier 2   # static scan only, no browser
python scripts/check-site.py --tier 3   # PLAY every game (opt-in, ~16 min)
python scripts/check-site.py --live     # tier 1 against maffsgames.co.uk
python scripts/check-site.py --only modular-battle
```
One-time setup: `pip install playwright && python -m playwright install chromium`.
**Python:** `scripts/` require Python >= 3.10 (`write_text` `newline=`, contract TEXT-WRITES). CI pins 3.12 in every `actions/setup-python` step, `scripts/bank_common.py` exits with a message naming the minimum below 3.10, and `scripts/check-python-version.py` holds both.
**In a Claude Code cloud sandbox** the CDNs are unreachable and the installed Chromium is not the one pip's
Playwright expects, so tiers 1 and 3 fail there identically on `main`: follow `docs/sandbox-checks.md`.

`check-leaderboard-coverage.js` verifies that code **exists**. It cannot tell you whether that
code **runs** — `chart-interrogator` and `modular-battle` were dead for six months after the
2026-03-22 sweeps (`96381d74`, `76514c70`) and passed the coverage check every time. `check-site.py`
is the missing layer:

- **Tier 1** loads every game, room, teacher page and portal page in headless Chromium — bare and
  once per `?level=` the game declares in `docs/rules/game-roster.md` (a roster label becomes a
  level key in `scripts/roster-levels.json`, the one table; an unlisted label is an error). FAIL on an uncaught
  exception, a `console.error`, a 404 on a local asset, or a main thread that stops answering
  (an infinite loop). External-CDN trouble is WARN, not FAIL. **Tier 1 also presses every level
  button** (30 Sep 2026): each game's every level control, in a fresh page, must reach
  `game_started` with no uncaught exception. Loading `?level=` URLs never presses a button, which is
  how `regression-rumble`'s Level 4 button sat dead: it set `l4`, a key its bank did not have.
  125 controls across 47 games; the method is commented in `check-site.py` at "Tier 1, level controls"
  (122 across 46 since `regression-rumble` was withdrawn).
- **Tier 1 loads every page the site serves** (2 Oct 2026, to-do §4 item 12), not only files named
  `index.html`. "Served" is GitHub Pages' Jekyll rule, encoded once in `jekyll_serves()`: there is no
  `.nojekyll`, so a file or folder whose name starts with `_`, `.`, `#` or `~` is not published, nor is
  anything in Jekyll's default exclude list; everything else is, `docs/` and `scripts/` included. So
  `games/sequence-solver/index-original.html` (a redirect stub) is loaded and
  `games/regression-rumble/_withdrawn.html` is not.
- **Tier 1 fails any page that scrolls sideways on a 320px phone** (2 Oct 2026, to-do §1.34). Every
  page is loaded again at 320×568, and every game is started through its first level control or Start
  button and measured again; `scrollWidth` 1px past the viewport is a FAIL naming the outermost
  elements past the edge. Measured with **Google's web fonts blocked**, so in the fallback font CI pins
  to DejaVu, the same every run (Jon's ruling: in Outfit 12 of the 44 overflows fit, and a gate must
  not depend on a third-party fetch; to-do §4 item 14 is self-hosting Outfit). No fixed pause: load
  event, KaTeX, `document.fonts.ready`, two animation frames. **Known overflows live in
  `scripts/checker-allowlist.json` under `tier1_phone_overflow`**, one entry per path and `at`
  (`load` or `start`) with its width and owning to-do item; CI fails on a new overflow and on a stale
  entry (one that now fits), so **the PR that fixes an overflow removes its entry**. Redirect stubs
  are not measured themselves; the check asserts each stub's target is. A game that starts at desktop
  size but not at 320×568 FAILs as "phone start unreachable". Four games start at neither by this
  method and are noted, not measured (`factor-theorem`, `six-sevens-bruv`, `trig-worms`,
  `test-the-claim`; reasons in the to-do's §1.34). Commented in `check-site.py` at "Tier 1, phone
  width". **The phone pass is seeded** (3 Oct 2026, to-do §4 item 16): `PHONE_SEED` replaces
  `Math.random` before any page script runs with mulberry32 seeded by the FNV-1a hash of the page's own
  `location.pathname` (e.g. `/games/moments-master/`), so every run draws the same first question and
  option order and the verdict cannot flip between runs of one commit. Only the phone pass is seeded.
  A seed measures one draw, not a game's worst question: a game whose width depends on the draw is
  recorded in the to-do with its question ids (`moments-master`, §1.40), because a
  `tier1_phone_overflow` entry for a draw that fits fails as stale. **Never add retry or re-run
  logic to CI**; make the check deterministic instead. `--phone-widths FILE` writes every phone
  measurement to JSON so two runs can be compared.
- **Tier 2** scans every inline `<script>` and every `room.js` for the loop shape that froze
  modular-battle. Unlisted hits FAIL. Reviewed-safe loops live in `scripts/checker-allowlist.json`,
  keyed on **file + enclosing function name** (not line number), each with a written reason.
- **Tier 3 plays the games** — finds the options, clicks one, waits for the question to turn over,
  repeats. It is what tier 1 cannot be: modular-battle's freeze was on the *second* question, and a
  page load never gets there. Baseline 2026-09-23: **190 PASS, 0 FAIL, 6 WARN, 115 UNSUPPORTED**
  across 311 runs, 1544 questions played, ~16 min. Opt-in (`--tier 3`); `--tier all` is still 1+2.

**Three things about tier 3 that are load-bearing:**

- **UNSUPPORTED is not a failure, and the distinction is the whole point.** Tier 3 drives pick-one
  options and typed answers. A drag game, a canvas, a build-the-answer keypad or a second phase it
  cannot complete comes back UNSUPPORTED and never fails the run. The first draft called 118 of
  those FAIL — noise on that scale is how a checker gets ignored, and the one real failure inside it
  goes too. FAIL now means a crashed tab, a frozen main thread, a mid-play throw, or an option that
  cannot be clicked. The UNSUPPORTED list is the coverage ledger: record a game in
  `checker-allowlist.json` under `tier3_exceptions` **only once you have read it**, because what
  makes the ledger useful is that a game *newly* arriving on it is a change worth chasing.
- **Progress is read from the game, not the DOM.** 95 of 96 games fire `question_answered` with a
  `question_index` and 95 fire `game_completed`, so tier 3 hooks `window.mfg` through an accessor
  and counts events. Watching the options for a change instead is simply wrong for a binary game:
  `prime-or-composite` renders the same two buttons, PRIME and COMPOSITE, for every question it ever
  asks.
- **Options are found by behaviour, never by markup.** 27 games use `id="options"`, 8 use a class
  containing `option`, and **60 use neither**. Tier 3 takes every visible element carrying a click
  handler — as an `onclick` property (index-laws, suvat) or via `addEventListener` (angle-ace,
  matrix-crunch) — and groups by **parent alone**. Adding the class to that key splits
  prime-or-composite's `ans-prime`/`ans-composite` pair into two groups of one.

**Duplicate options are a WARN, deliberately.** A repeat in a pick-one group is a real defect —
Trig Worms shipped `-5.1` twice — but `expectation-station`'s stage 1 is a *tile bank* filling
several blanks, so `es_gcse_001`'s `['0.25','0.25','0.50','0.10']` is authored on purpose. Nothing
in the DOM tells the two apart, so the run reports it and a person judges.

**Timers are NOT throttled in headless Playwright.** `docs/game-integrity-2026-09-21.md` §5 says an
automation tab reports `document.hidden`, throttling timers to ~1.5/sec, and recommends draining
`setTimeout` callbacks by hand. That is true of the **Chrome-extension** tab and false here:
measured 2026-09-23, `document.hidden` is `false` and three chained 200ms timeouts finish in ~620ms.
Tier 3 waits on the game's real timers, so it sits through the delays a student sits through.

**When to run it:**

- **Before every commit touching `games/` or `escape-rooms/`.** No exceptions.
- **Any site-wide sweep runs it before committing** — a sweep is exactly what killed those two
  games, and the damage is invisible until someone opens the page.
- **Live verification uses `--live`, never a plain reload.** It cache-busts every page load.
  Chrome will happily replay the previous build and hand you a clean pass that means nothing.
- A **network guard is mandatory in every mode**, `--live` included: requests to the Apps Script
  endpoint, GA/gtag collect and Firebase are aborted over both HTTP and WebSocket, and the run
  fails if one completes. Checking a page must never write a row into the production Events
  sheet or a score into the live leaderboard.

`.github/workflows/check-site.yml` runs **tiers 1 and 2** on every push and PR. No secrets, free
runner. **Tier 3 is not in CI** — it takes ~16 minutes against ~85s for the other two, and it is new.
Putting it in CI is Jon's call once he has seen a few runs.

**Tier 3 is regression-proven, the same way tiers 1 and 2 were.** Restoring `1a407fe`'s
`while (choices.size < 4)` to modular-battle's `generateChoices` fails all three runs of
`--tier 3 --only modular-battle`; restoring the fixed version passes 24 questions. Note what that
proves and how: the loop does **not** hang politely enough for the watchdog — it allocates until
Chromium kills the tab, and Playwright reports "Target crashed". That is reported as *the page
crashed the browser tab*, not as a driver error, because blaming the checker for the one bug this
tier exists to find is how the tier stops being believed.

### Tier 4, layer A — bank extraction + lint (`scripts/extract-banks.py`, `scripts/check-banks.py`)

Tiers 1–3 prove a page runs and can be played. None of them inspects the *question
data* — matrix-crunch's duplicated determinant option, formula-unlocked's
`correct_override` collision, and normal-navigator's index patches all survived every
green checker run this repo has had, and were each found only by Jon playing the games.

Layer A closes that gap for **static data defects**: `extract-banks.py` reads every
game's question bank back from the live page under Playwright (post any runtime
patch), and `check-banks.py` lints it against eleven rules (B1–B11 — missing/duplicate
answers, duplicate questions, bank size, session-length overpromise, draft-prose
leaks, text that loses its spaces on render, duplicate object keys, hand-written index patches,
`correct_override` usage, options equal in value). **`data/check-ledger.json`** tracks every known violation
per game; CI (`.github/workflows/check-site.yml`) fails only on a violation not yet in
the ledger, or a ledger entry that no longer reproduces — a tracked, unfixed defect is
not a failure.

**B7, text that loses its spaces on render (rebuilt 2 Oct 2026, to-do §1.31).** Its KaTeX half used
to match two call shapes, `K(x.field)` and `katex.renderToString(x.field)`, and so never saw the 50
games that render through `rk`, `rkStr`, `tex`, `kx` and the rest (`docs/audit-katex-wrappers.md`).
Now, with no per-game list: **render sites are found by behaviour** (a function whose parameter, or
a local derived from it, reaches `katex.render`/`renderToString`/`MaffsText.html`, to a fixed point);
**what reaches each site is rebuilt per question** (locals, ternaries both ways, `||`, callbacks,
`shuffle`-like selectors), with **its guards evaluated per string**, so an option the game shows by
`textContent` is never counted; a game function on bank data is **computed in the page**, after
putting the page in the state that question sets where the function reads game state; and every
string is **rendered in the page through the site's own callee** (`extract-banks.py`), read as the
student sees it (`.katex-html`, a positive-width `.mspace` as a space). **The test**
(`bank_common.katex_lost_word_spaces`): a space the source has between two tokens is gone and one
of them is a word, 3+ letters or a 2-letter function word from a fixed list (`to of is as or an in
on at by if so no be do up it we he me my us am`), so maths products (`mg`, `bx`) never count and
units (`13 cm`) are out of scope. A site that cannot be rebuilt is listed by `--ci` as
`unresolved`, one fed only by a generator as `runtime-only` (log-laws Solve, free-daily-pizza,
graph-transformer, quadratic-factoriser; to-do §4 has the runtime-hook candidate), never a failure.
First run: 277 strings in 12 games, all of them in the audit's second count, 30 of 30 hand-read
hits genuine; the audit's other 246 strings were guarded (217), two-letter products (13) or other
(16). B7 alone has `RULE_MAX` 800. Fixtures: `check-banks.py --selftest`, and `--selftest-live`
renders them in a real page. Extraction takes about 40s longer for it.

**B11, options equal in value (2 Oct 2026, PR 51).** Two options that are different strings but
the same value (√50 beside 5√2) are invisible to B2 and to `MaffsOptions.build()`, which compare
strings. B11 parses every option with `bank_common.parse_value()`/`equal()` (SymPy; the one copy,
shared with `scripts/scan-value-equivalent-options.py`) and compares the distinct options within
each answer unit. An option it cannot read is never guessed at. A question whose ask names the form
("Write in standard form", "Simplify") is listed in `scripts/checker-allowlist.json` under
`b11_form_questions`, with a reason quoting the ask. **B11 findings are identified by content, not
position:** `bank_common.content_id()` is the SHA-1 of the whole question's canonical JSON, plus an
ordinal over exact copies, so inserting or reordering questions never turns a known pair into one
new + one stale entry. The whole question is hashed because a narrower hash (stem + ask + options)
gave one id to 74 groups of different questions in 21 games: simultaneous-solver's "Find x"
questions differ only in `sys`. The cost: editing any field of a question gives it a new id. `--ci` also fails in two cases beyond the
ledger diff: a bank the ledger knows as readable extracts as a generator (with the KaTeX CDN
unreachable, three games come back empty and every rule would pass them quietly), and a
`b11_form_questions` entry that matches nothing (the question changed; re-read it).

**Every finding is identified by content, not by bank index or line (to-do item 7, PR 52, 2 Oct
2026).** On 28 Sep the OpenDyslexic change moved `test-the-claim`'s known B8 entry from line 527 to
526, and CI failed on a defect it already tracked until the entry was moved by hand: a position-based
id turns any edit above a known defect into one new + one stale entry. B1, B2, B6, B7 and B10 now use
the question's `content_id()`. B3 is named after every copy in its group, sorted, so it survives
swaps too. B7's KaTeX and MaffsText halves, which carry no question, use the SHA-1 of the string plus
an ordinal. B8 uses the enclosing function (else top-level variable, else `(top level)`), the
duplicate keys and the SHA-1 of the object's text. B9 uses the target as written and the SHA-1 of
the right-hand side. B4, B5 and B11 are unchanged. The location goes in the detail and the line in
`line`. **Three things now change an id, all expected:** editing the content itself (a question's
fields, or a comment inside a B8 object), renaming a B8 object's enclosing function or variable, and
changing either syntax rewrite in `bank_common._shim_for_parser`, which B8 and B9 hash through and
which changes every B8/B9 id at once.

**`--write-ledger` merges; it never rebuilds (to-do §4 item 10, PR 53, 2 Oct 2026).** Only games this
run actually linted, or true generators the ledger already records as such, are replaced. Every other
game keeps its record byte for byte and is reported as carried, with its reason (withdrawn/off-roster,
not selected by `--only`, bank missing, bank not read) and entry count. So regression-rumble's three
B4 entries survive every write, and `--only=x --write-ledger` touches only `x`. **It refuses (exit 1,
nothing written)** when a bank the ledger knows as read (`generator: false`) came back missing or as a
generator, the KaTeX-CDN-unreachable case: a partial extraction is never the basis of a full ledger
write. A game new to the ledger that did not read is reported, not written; that includes a new
true generator, which has to be added deliberately.

Layer A is one of five designed layers, A–E; only A is built. **Full design, what each
layer catches, what none of them can (wording and pedagogy stay Jon's call), and the
proposed new-game gate: `docs/checker-tier4-design.md`.**

### No rejection sampling

**Build the candidate pool, dedupe on the same representation the answer check uses, shuffle,
slice.** Never draw at random and retry until the set happens to be big enough.

`while (choices.size < 4) { choices.add(randInt(0, mod - 1)) }` froze the tab on ~25% of
modular-battle's questions, because a modulus below 4 can never yield 4 distinct remainders.
Expectation Station had the same shape latent in its distractors. A loop that terminates only
when the dice cooperate is a hang waiting for the right question.

The test that separates a safe loop from a hanging one: **does a counter advance on every pass,
whatever the draw returns?** A Fisher-Yates shuffle reads `arr.length` and calls `Math.random`
just like the loop above, but its `i--` runs every time, so it is bounded. Rejection sampling
advances only when the draw happens to be new.

Constraints on distractors — sign, form, denominator — are **per-scenario properties, not global
rules**. Model them on the scenario that needs them rather than filtering a global pool until
what survives fits.

**Dedupe the distractors against each other, not just against the correct answer.** Trig Worms
filtered out candidates equal to the correct answer and nothing else, so when `asin` and `atan` of
the same near-zero ratio both returned -5.1 it shipped a question with **the same option twice**.
Where the candidate list can collide, top it up from a deterministic ladder (correct ±5, ±10, ±20,
clamped to the valid range) rather than redrawing. Finite list, no retry, always terminates.

### Assembling a question's options — `MaffsOptions.build()`

**Any new game assembles its options with `schools/assets/options.js`. Do not hand-roll it.**

```html
<script src="../../schools/assets/options.js"></script>
```
```js
const opts = MaffsOptions.build(q.correct, q.d);   // replaces shuffle([q.correct, ...q.d])
```

It guarantees the correct answer appears exactly once, that no two options share a key, and that
the order is shuffled by a bounded Fisher-Yates — never by retrying a draw. Options are compared on
`String(value)`, which is exactly what `dataset.val = v` stores and what the marking code compares
(canon §7.1). Deduping on any other representation would let through a pair the answer check cannot
tell apart, which is the whole failure being prevented.

**Why this exists rather than the rule above alone.** The Trig Worms lesson was written down as a
rule for authors and could not be applied platform-wide, because there was nowhere to apply it —
**32 games each hand-roll `shuffle([correct, ...d])` and not one checks for a collision.** Two more
shipped one, in shapes the Trig Worms rule does not describe:

- `matrix-crunch:171` **authored** it — `det([[6,2],[3,1]])` is 0 and `'0'` was listed in its own
  distractor array, so the question rendered **0, 0, 12, 6** with two buttons both marking correct.
- `formula-unlocked:295` **drifted** into it — a late `correct_override` was set to a string
  identical to the question's third distractor, so the override and that distractor became twins
  and the bank's real `correct` form never reached the screen at all.

**It cannot invent a replacement for what it drops.** A bank that authored a collision has one
fewer real option than its author intended, so those two questions now render **three** options,
honestly short — the same call modular-battle makes when a modulus of 2 has only 2 residues. It
warns to the console when it drops one (`console.warn`, never `console.error`, which would fail
tier 1). **Fixing the bank is still a teaching call**; this only guarantees the collision never
reaches a student.

**It cannot see two options that are equal in value.** To `String(value)`, √50 and 5√2 are different.
`coordinate-geometry-dash:233` shipped both, with only 5√2 marked right: a student who picked √50 was
marked wrong for a correct answer (fixed 28 Sep, to-do §1.24). A scan of every bank found the same
shape in 10 more games (`docs/scan-value-equivalent-options.md`). The guard belongs in the checker,
not here, because marking compares strings. Checker rule B11 (tier 4, layer A, 2 Oct 2026) now
fails CI on any new value-equal pair. **Never offer the answer in a second form unless the
question's ask names the form**; when it does, list the question in `checker-allowlist.json`'s
`b11_form_questions` with the ask quoted.

**Wired into `matrix-crunch`, `formula-unlocked` and `proof-builder` only.** The other ~28 games
hand-rolling this were deliberately left alone — that retrofit is a separate pass, and sweeps are
what killed `chart-interrogator` and `modular-battle` for six months.

### Check the generator's own range

Trig Worms picked its angle from `5*Math.floor(Math.random()*17)+15`, which is 15..**95**, with a
comment claiming it avoided 90. Neither 90 nor 95 can be the non-right angle of a right-angled
triangle; at 95 the adjacent goes negative and the game asked for a side of **-0.8**. It had been
doing that to 11.8% of questions, at every difficulty, since the game shipped.

**A comment saying a range is safe is not evidence that it is.** When a generator picks from a
range, enumerate the endpoints and ask what the game does at each one.

## Level Colours
| Level | Colour | CSS Var |
|-------|--------|---------|
| Year 6 | Indigo | #6366f1 |
| KS3 | Green | #22c55e |
| GCSE | Blue | #3b82f6 |
| A-Level | Orange | #f97316 |
| Further | Purple | #8b5cf6 |
| Level 4 | Red | #ef4444 |
| Core Maths | Sky | #0ea5e9 |

## Scaffolds fade, and never pre-announce the answer

Jon's rule, 22 Sep 2026. A visual aid earns its place by building the model, and then by getting
out of the way.

- **A scaffold is withdrawn once the student can work without it.** Modular Battle's dot grid now
  hides after 2 correct and returns after 2 wrong in a row. Showing it on every question turns
  "46 mod 7" into "count the red circles" — the student never divides. The picture teaches the
  model; **removing it is what embeds it.**
- **A visual aid must never give the answer away before the student has thought.** If it can only
  be made useful by pre-marking the answer, prefer showing it *after* they answer, as the reason.
- **If it cannot be drawn honestly, do not draw it.** Modular Battle scaled its dots to fit a
  40-dot cap, and scaling a count cannot preserve a remainder — it displayed 3 for an answer of 4.
  Draw it in full or omit it; never a lossy version of something that has to be exact.

## Accessibility
- **Aa toggle** on every game — OpenDyslexic font, increased spacing
- State persists in localStorage (`mfg_accessible`)
- Colour feedback: tick/cross symbols alongside colour
- `prefers-reduced-motion` respected

## Tiered Question Banks
Games load level-keyed banks via URL param: `/games/{slug}/?level=level4`
```js
const QUESTIONS = { ks3: [...], gcse: [...], alevel: [...], further: [...], level4: [...], year6: [...] }
```

## Firebase Leaderboard (LIVE)
- A status that depends on other records is computed at display time, never stored — see `docs/canon.md` §9 "Architecture".
- Firebase Realtime Database (europe-west1, project `maffsgames-c1c9f`)
- Anonymous score submission — `MaffsLeaderboard.submitScore(slug, level, score, questionsAnswered)`
- 3-letter arcade initials (profanity filter, ~50 blocked combos, localStorage persistence)
- High score detection: gold trophy (all-time), blue star (weekly best)
- All-time best shown as target on each ticker entry
- `recent_scores` feed powers the portal ticker (reads the latest 50 and shows the newest 20 from games with a portal card; TICKER-LISTED, #940, 27 Nov 2026). The client no longer prunes it: the database rules in `firebase/database.rules.json` (source of truth, create-only; emulator tests in `firebase/rules.test.mjs`) refuse every delete and overwrite; **deployed and verified live 30 Sep 2026**, so a score can now only be deleted in the Firebase console. Deploy, verify, roll back and the manual prune: `docs/firebase-rules-deploy.md`
- **Eligibility is completion, not a question count** (23 Sep 2026). A run that reaches the game's own end ranks; `submitScore()` must only ever be called there. Every unsubmitted score is logged with its reason. The old 10-question gate silently kept 13 games (Prime Sprint, Estimation Golf, Equatle, Gantt, Chart Interrogator …) off the leaderboards since launch
- Wired into 94 of the 96 live games (`constructions-lab`, `given-that` excluded — non-scored; `regression-rumble` withdrawn 30 Sep 2026, declared `WITHDRAWN` in the coverage check, its boards kept); recounted from the repo 29 Sep 2026, plus `six-sevens-bruv` and `free-daily-pizza` on 30 Sep. Four of the 94 carry a call-site gate declared in `HELD`: `estimation-golf`, `equatle` and `distinctly-average` submit nothing today, `log-laws` submits its Laws drill only — so 90 submit unconditionally. `six-sevens-bruv` submits its 20- and 40-question sessions to levels `q20`/`q40` and its clear-the-grid sessions to no board. `free-daily-pizza` submits mixed-stage practice to `practice-q20`/`practice-q40` (single-stage practice ranks nowhere: history only, under `stage-s1-q20` etc.) and each UK day's pizza to `daily-YYYY-MM-DD`, a pattern declared off the hub in the coverage check's `OFF_HUB_LEVEL_PATTERNS`. Coverage enforced by `scripts/check-leaderboard-coverage.js`, which since 30 Sep 2026 also fails if a submitting game is missing from the hub registry (`leaderboards/index.html` `GAMES`) or listed with levels other than the ones it submits under (canon §9)
- Device-local score history alongside it: `schools/assets/score-history.js` (`MaffsScoreHistory`) — last 10 runs per game+level, `localStorage` only, no server call
- Public hub page: `/leaderboards/index.html` — rolling 7-day top scores + all-time-high per game, plus a "Your Scores" device-local section. See `docs/canon.md` §9 for full detail
- Certificates planned for Phase 1b (still not built)
- **Lesson from the retrofit:** the July rollout shipped the feature to every game but left the
  old *"Global leaderboard coming soon"* copy in place — 78 games told students the leaderboard
  did not exist while submitting their scores to it. Fixed 2026-08-26. When rolling a feature out
  site-wide, grep for the placeholder copy it is meant to replace.

## Project Overview (moved from CLAUDE.md, 1 Nov 2026, contract CONTEXT-SLIM)

Free curriculum-aligned maths games for UK schools, and escape rooms. The games are `docs/rules/game-roster.md`'s listed sections, plus The 6 P's, a page listed 27 Oct 2026 through `data/games.json` "pages"; the rooms are §11.1, whose live ones the hub `escape-rooms/index.html` shows (Regression Rumble withdrawn 30 Sep 2026 pending a data rebuild). No count is kept here (§7.5.3). Separate from MathsWins (mathswins.co.uk).

- **Repo:** https://github.com/OrthogonalMaffs/maffsgames
- **Live site:** maffsgames.co.uk (GitHub Pages)
- **maffsgames.com:** bought 24 Sep 2026, 301-redirects to maffsgames.co.uk at the Cloudflare edge
  and serves nothing of its own. See `docs/domain-maffsgames-com.md` — including why the .co.uk stays
  canonical, and the two IONOS prompts to ignore
- **Contact:** contact@maffsgames.co.uk
- **BMC:** buymeacoffee.com/maffsgames

## Before pushing: `python scripts/check-changed.py`, not the full local suite (canon §7.8, 4 Oct 2026) (moved from CLAUDE.md, 1 Nov 2026, contract CONTEXT-SLIM)

**Why:** the repo is public, so CI minutes are free, and the
full local run was a slower second copy of CI with known Windows-only false failures (todo §4 item 18).

Measured (serial ->
two queues): docs-only 353 -> 167 s; one game 1565 -> 1375 s; shared asset (#232's files) 4198 -> 2907 s.
The last line printed is the PR line "checks deferred to CI: ..." (tiers 1-2, tier 4 banks, leaderboard
coverage). `--files a b` plans for given paths; `--workers 1` runs the light queue serially too.

## After merging: watch main's full run (Jon, 5 Oct 2026) (moved from CLAUDE.md, 1 Nov 2026, contract CONTEXT-SLIM)

**Why:** a PR runs only the verifiers its changes select, so a
group that has outgrown its timeout passes on every PR and fails only on main. Group B was cancelled at
its 12-minute limit on every main run from #68 to #71, and it was seen only when a PR touched every game.

**Why:** the per-run clock failed twice in 160 runs, both single-line stalls on unchanged
code, and never saw the one real regression (the median did). Each job's summary lists every verifier's duration.

## Local render testing — ALWAYS use the stub server (moved from CLAUDE.md, 1 Nov 2026, contract CONTEXT-SLIM)

Every page loads `schools/assets/analytics.js`, which posts to the live Apps Script endpoint and
into the production Events sheet.

The script swaps analytics.js for a no-op and leaves every other byte untouched.

Three things that cost time on 21/09, local or live:

Chrome will happily
  replay the previous build and hand you a clean pass that means nothing. It can fake a green as
  easily as a red, locally and on Pages.

**The automation tab reports `document.hidden`**, so timers throttle to ~1.5/sec and any
  poll-based test driver stalls.

## Tech Stack (moved from CLAUDE.md, 1 Nov 2026, contract CONTEXT-SLIM)

- KaTeX via CDN for math rendering
- GitHub Pages hosting
- Firebase Realtime Database for leaderboard
- GA4 + Google Sheets dual analytics via `mfg()` wrapper
- GA4 country tabs and the 'GA4 summary' tab (weekly figures + 3 charts) are Apps Script, NOT GitHub Actions: `docs/apps-script-ga4-country.js` + `docs/apps-script-ga4-summary.js`, one 06:00 trigger (setup `docs/ga4-country-setup.md`; tests `scripts/test-ga4-country.py`, `scripts/test-ga4-summary.py`). No repo workflow writes the Sheet and there are no repo secrets.

## Where things live (read on demand, not every session) (moved from CLAUDE.md, 1 Nov 2026, contract CONTEXT-SLIM)

- **Archives** (history only, never loaded by default): `docs/history/claude-md-archive.md` (this file's dated
  handovers and state sections to 7 Oct 2026, and the reference sections canon already holds),
  `docs/history/handover-home-archive.md`, `docs/history/handover-cloud-archive.md`.

## Start of task: a new worktree from origin/main (ESCAPE-SET-CHECKS, 11 Oct 2026) (moved from CLAUDE.md, 1 Nov 2026, contract CONTEXT-SLIM)

**Why:** on 11 Oct 2026 a session ran
`git pull origin main` in the primary worktree, which was sitting on an old task branch, and fast-forwarded
that branch to main; undoing it needed Jon.

## End of task: remove the task's worktree (WORKTREE-CLEANUP, 11 Oct 2026) (moved from CLAUDE.md, 1 Nov 2026, contract CONTEXT-SLIM)

Remote branches are deleted by GitHub on merge (repo setting, 12 Oct 2026).

**Why:** worktrees were made per task and never removed; 35 had built up by 11 Oct 2026.

## Typed fractions: one stacked input (contract FRACTION-STACK, 3 Nov 2026)

The reason for §7.6.1's line "Typed fractions use MaffsFractionInput". Jon's ruling (every fraction on screen stacked, never 1/3)
covered what a game shows, but nothing covered what a student types: the shared stacked input, `MaffsFractionInput`
(`schools/assets/fraction-input.js`), existed from 27 Oct (contract POSSIBLY-MAYBE) and no rule required it, so Who Ate All the
Pies? shipped its own side-by-side boxes with a "/" between them, a typed 1/3. The fix is at the shared layer: games type a
fraction in `MaffsFractionInput` (Pies moved on 3 Nov), and `scripts/check-fraction-input.py` fails a page under `games/` or
`the-6-ps/` that builds fraction boxes of its own. It warns first (§7.8.4) through the shrink-only `scripts/fraction-input-warn.json`,
seeded with the two pages that need a whole-number box for mixed numbers, which the shared input does not have yet: The 6 P's and
How Many Parts?. The follow-up gives it that box and moves both. The list emptied when How Many Parts? moved (contract
HOW-MANY-PARTS-FRACTION, #1017, 9 Dec 2026), and it and the check's warn code were deleted the same day (contract WARN-LISTS):
a page with its own boxes now fails, with no warn path.

## CLOUD-LEAN: the cloud lane's rules, and main's run in one line (Jon, 2 and 3 Nov 2026)

The reasons for AGENTS.md's CLOUD-LEAN lines. Each was a ruling or a lesson that lived only in a handover or a chat, so
every cloud session had to re-learn it.

- **No local suite in the cloud.** "Run check-changed.py before pushing" was set for the home machine (§7.8, 4 Oct 2026),
  where it saves CI runs. In the cloud container it takes about 70 minutes (two hours and unfinished on 2 Nov, when a
  change selected all 229 checks) and always reports the same 25 known failures (the KaTeX CDN is blocked, WebKit is
  missing) before CI runs the same checks without them. CI minutes are free (the repository is public), so the local run
  was a slower, noisier copy of the Gate. Jon ruled it out for the cloud lane on 2 Nov; it stood as a handover note until
  this contract. What remains by hand: the worst-case test where §7.8.4 needs it, and the selftest of any script the
  change touches. The home lane kept check-changed.py, and SR-27 described its verifier-only case, until HOME-LEAN
  (below, 15 Nov 2026) replaced both: neither lane runs it now.
- **A fresh context is a new session.** `/clear` empties the conversation but keeps the session's container and the clone
  it started with. On 3 Nov a session cleared with `/clear` reloaded Sunday 1 Nov's rules from its original checkout
  (0925c2fb, before RULEBOOK merged) and failed the load test; a new session, cloned that day, passed it. So when Jon asks
  for a fresh context, the cloud lane starts a new session from the handover.
- **The identity check is WSL-only.** AGENTS.md's check for `Vector52F` was written for the WSL machine (§12, "WSL
  retirement", GT-EXPLAIN), but cloud sessions load the same file. Cloud sessions commit as `Claude
  <noreply@anthropic.com>` and always have (Jon, 3 Nov); the squash merge `merge-pr.py` makes lands on main as Vector52F
  (for example 2a635bd, #642), so main's history carries Jon's identity either way.
- **Main's run after a merge, in one line.** The rule "wait for main's full run and report it" (§12, "After merging", 5 Oct
  2026) had no tool: every agent polled GitHub and read the job results itself, in every lane, after every merge.
  `merge-pr.py` already held the reader and the definitions of finished and green (§7.8.3, (b)), so the watch reuses them
  instead of being a second copy: `--watch-main [<sha>]` and `--watch` after a merge print one line, `GREEN`, `RED: <failed
  jobs>`, `NOT FINISHED after <n>s` or `NO RUN FOUND`, and exit 0 only for green. The guard is not changed by it. Its
  selftest covers all four outcomes, and a watch planted to trust the run's own status (green while a job still runs) is
  caught.

## HOME-LEAN: neither lane runs check-changed.py before pushing (Jon, 15 Nov 2026)

The reasons for AGENTS.md's pre-push line. CLOUD-LEAN (above) took the local suite away from the cloud lane; this takes
it away from the home lane too, so the PR's Gate is the check for both.

- **The cost.** On ESC-BAND-SLIM (15 Nov), a change to index.html selected 260 checks. check-changed.py had run 194 of
  them in 48 minutes, with about an hour to go: about 110 minutes before the PR could exist, after which the Gate runs
  the same checks in CI in parallel. It was stopped at 203 of 260, with none failed. CI minutes are free (the
  repository is public), so the local run was a slower copy of the Gate, as it was in the cloud.
- **Jon's rulings.** 15 Nov 18:12, on that report: "are we going overboard on the checks ?" 15 Nov 18:13, to: the home
  lane stops running check-changed.py before pushing and the PR's Gate is the check, as for the cloud lane since
  CLOUD-LEAN; by hand before the first push it keeps the personal-details scan, the skip-CI word check, the self-test of
  any script it changed and any worst-case test canon §7.8.4 requires: "yes please, taking 2 hours for a check is tooo
  much". In force from 18:15.
- **What stays by hand, before the first push, in both lanes:** the personal-details scan of the added lines, the commit
  messages and the PR body; the skip-CI word check (a squash copies the PR text into main's commit); the selftest of any
  script the change touches; the worst-case test where §7.8.4 requires it.
- **What does not change.** check-changed.py stays as an optional local tool, for a quick answer on a few checks; it is
  never a merge condition. Neither merge-pr.py nor the workflow reads its output. SR-27 (§0.3), its verifier-only
  substitute list, is superseded and kept as history.

## MERGE-ROUTE (retired 16 Nov) and CLOSE-OUTS (Jon, 10 Nov 2026)

**R1, the merge route: retired by Jon, Mon 16 Nov 2026, 09:41** ("agree. we retire it completely please"; contract
MERGE-ROUTE-RETIRE). The ruling of 10 Nov let a session whose `gh auth status` failed squash-merge by hand through the
GitHub connection, repeating merge-pr.py's checks itself.
- **Why it went.** Its trigger was a false test. In Claude Code cloud sessions GH_TOKEN is a stand-in and requests are
  authenticated by the session's network proxy, so `gh auth status` reports the token invalid while `gh api`, the only
  transport merge-pr.py uses, works (cloud diagnostic, 16 Nov 2026 09:40 UTC: `gh auth status` exit 1, "The token in
  GH_TOKEN is invalid."; `gh api .../commits/main` exit 0; `merge-pr.py --watch-main c73ea61` read main's state). Every
  cloud merge from 10 Nov took the hand route on that false signal. A hand-written merge message depends on care where
  merge-pr.py disarms every skip marker itself: a live "[skip ci]" in the message meant main never ran its full checks on
  #631 (34bac35, 2 Nov, before the ruling) and #793 (c73ea61, 16 Nov; both runs then dispatched by hand, green).
- **What holds now.** merge-pr.py is the only merge route, in both lanes (AGENTS.md). If it cannot reach GitHub, the
  session stops and reports its output; the PR waits. The todo row CLOUD-MERGE-TOKEN's cause is the false test above.
- **The original text** stays in git history: docs/canon.md at c73ea61, this section's R1.

**R2, cloud close-outs.** Reason: a PR cannot record main's run on its own merge commit.

> STANDING RULE (Jon, Tue 10 Nov 2026, 13:13): cloud close-outs ride on the lane's next task.
> A PR cannot record its own merge, because main's run on the merge commit exists only after the merge, so there is no separate close-out PR. The first commit of each cloud task (straight after the claim commit, where the task claims a listed game) closes out every cloud PR merged since the last close-out: (1) its contract file moves from docs/handover/contracts/ to docs/history/contracts/; (2) its handover entry records the merge commit, the merge route (merge-pr.py, or the standing merge-route ruling with the gh auth output), and main's run IDs on the merge commit with their results. If main's run on any of those merge commits is red, or neither the session nor the contract can confirm it, STOP and report before the task's own work. The task's PR body lists the close-outs it carries. Close-outs left when the lane has no next task go in the home lane's next docs PR. The home lane records this rule in AGENTS.md in its next docs PR.

Home lane: recorded in AGENTS.md by HOME-DOCS-1110.

## RULES-EMULATOR-TEST: a rules change is proven in the emulator suite (Project Claude, 11 Nov 2026)

Rule (AGENTS.md): a Firebase rules change adds its REFUSE/ACCEPT cases to `firebase/rules.test.mjs` and runs the emulator suite before Jon deploys; the console's Rules Playground is optional, never the proof.

Reason: #728 (FIREBASE-ESCAPING) changed `recent_scores` `game` and `level` with no suite case; its only test was a Playground payload with `"timestamp": <now in ms>`. The rules accept a timestamp only within 60 s of the server's clock, so the "accepted" test failed unless the current millisecond was typed within a minute, and the "refused" test was refused by the timestamp rule whether or not the new rule worked. The suite builds a valid timestamp itself (`goodRecent()`). Contract RULES-EMULATOR-TEST added four cases (36 of 36 pass; the three refusals fail against the pre-#728 rules) and moved the deploy doc's tests to the suite.

## DASH-MINUS: a dash before a number reads as a minus (Jon, 3 Nov 2026)

The reason for §7.1's "No dash before a number, a variable or a minus sign". An answer option in Terrible Advice read
"Victor is wrong — x = 625", which a student reads as "−x = 625". The struggling student, the platform's first reader, is
the one least able to tell a dash from a minus sign, and a sign error is exactly the slip these games teach against.
Nothing checked for it.

- **Why 206, not 84.** A sweep on 1 Nov counted 84 in 24 games: a dash before a digit or a variable. The check counts what
  the rule says: "£" before a number (68 of Better Value's 79 were "better value — £74"), an opening bracket, a value filled
  in at run time (`${…}` in a template, `{{…}}` in a room), and every spelling of the dash (146 of the 206 were `—`
  escapes in a script string). The words "a", "A" and "I" are words, not variables, when a word or an apostrophe follows
  ("— a census would be better", "— I am"), and so is a letter hyphened into a word ("– A-Level"); "— a·b" and "— I²" are
  variables (Jon approved both calls, 3 Nov). Code comments are not student-facing and are not read.
- **Answer sets change together.** 125 dashes sat in the same answer sets as hits but before a word ("Yes — both are
  force" beside the key "No — [M L T⁻²] ≠ [M L T⁻¹]"). Changing only the hit would have made the key the one option with a
  colon, a tell. Every option of a set with a hit changed with it (74 of those dashes); sets with no hit were left alone.
- **Verifiers read the punctuation too.** Three verifiers found an option's verdict by its dash (Core Maths 2B's SR-31
  lead, the muppet games' "is correct —"); with colons they would have gone quietly blind, not failed. They read both
  separators now, and eleven quoted options were synced to their new text.

## QUESTION-ID: hard questions by question, not by position (Jon, 3 Nov 2026)

The reason for §1.3's `question_id`. Sequence Solver is the hardest game on the Sheet in both logging eras, and its
re-read (SEQ-SOLVER-REREAD, #647) found every question answerable as keyed, so the question became which questions
students fail. The Sheet could not say: `question_answered` carried `question_index`, a position in a shuffled round, so
the Dashboard's "Hardest Questions" table ranked positions, and no game's difficult questions could be found from the
data. The privacy page already gave the purpose ("which questions students find difficult").

- **One shared layer, not 109 call sites.** Every game sends `question_answered` its own way, so the rule lives in
  `analytics.js`, which every event already passes, and the games move onto it one by one, warn first. The hash is
  computed there, not in each game, so no game can send the text by mistake.
- **A hash, not the text.** The text is the game's own, never typed, but a hash keeps the payload small and the rule simple
  to check: the text never leaves the page. The decoder rebuilds the text from the bank and hashes it the same way;
  the check compares the two functions in Chromium on every Sequence Solver question and on awkward strings (accents in
  both Unicode forms, a no-break space, an emoji), so they cannot drift apart. FNV-1a's 32 bits make a collision inside
  one game's few hundred questions unlikely, not impossible: the check fails on one, with a real colliding pair planted.
- **Appended, never inserted.** `question_id` is the Sheet's last column, so no existing column moves (the column-order
  rule, `docs/apps-script-redeploy.md`).
- **Privacy wording (Amendment 1, Jon, 3 Nov 2026).** The contract's line, "Nothing a student types is ever sent", would
  have contradicted the same page: the portal logs search-box text and leaderboard initials are typed. The line reads
  "Which question was asked, as an anonymous code. Answers a student types are never sent."

## LIVE-BUG-RECHECK: the PR that fixes a todo row updates it (Jon, 8 Nov 2026)

§1's rows recorded live bugs, but nothing tied a fixing PR to its row, so fixes merged elsewhere, or only in part, left
rows open, and rows marked FIXED or DONE in their own text still sat in §1 owing a remainder. Nobody could tell from the
backlog which live bugs a student could still hit.

**TODO-TRIM (Jon, 19 Nov 2026):** A PR that fixes all or part of a docs/todo.md row rewrites the row to what is still
owed and moves the finished part, word for word, to docs/history/todo-done.md; the whole row moves when nothing is owed.
A row never records history. Why: the rule above moved a row only once nothing was owed, so open rows gathered each
PR's progress until todo.md was back at 152,931 bytes (its largest row 8,360 characters). `scripts/check-context-size.py`
now names any row over 1,200 characters as a warning, and its cap was lowered to the trimmed size plus 10 KiB.

## WARN-LISTS: an empty warn list is removed (Jon, 9 Dec 2026)

The reason for §7.8.4's line "An empty warn list is removed" and its AGENTS.md entry. §7.8.4 said how a warn list starts and
shrinks, but not what happens when it empties, so two were left empty with their checks' warn code: the look sign-off list
from 3 Nov and the fraction-input list from 9 Dec. A shrink-only list that is empty can never gain an entry, so that code
(reading the list, comparing it with the base, the warnings and their self-test cases) could never run again (Jon, 4 Dec:
"if it's dead, remove it"). The rule fixes it where it starts, for every warn-first check: the pull request that empties a
list deletes it and its warn code, and `scripts/check-warn-lists.py` fails any empty `scripts/*warn*.json` so the next one
is caught (Jon, 9 Dec: "Rule plus a check"). The Gate's per-line list, `scripts/ci-warn-list.json`, is empty too but lives
in the Gate's own files, so it is exempt by name until its own contract removes it (todo row WARN-LIST-CI); the exemption
fails once it is stale, and the exemption list is shrink-only.

## LANE-FLOW: briefs, queue folder and lane latitude (Jon, 14 Dec 2026; a trial)

The reason for AGENTS.md's brief, latitude and lane-ownership entries and for `docs/queue/`. On 14 Dec Jon relayed about 14 lane
reports to Project Claude; about 3 needed his judgement. About 6 were infrastructure, about 3 were lanes stopping because a
contract's DO NOT TOUCH or STOP IF forbade a fix they knew (the home lane stopped on Free Daily Pizza's fold), and about 2 were
Project Claude's own contract errors. "Before every task" required all seven fields and stopped on any missing one, "any other
unexpected event" was a stop, and no written channel ran from a lane to Project Claude, so every question went through Jon.
Jon (19:29-19:32): lanes are Claude too and should fix their own problems; problems go to a central place Project Claude reads;
plain-English briefs instead of seven-field contracts; "we run a trial for a few days and see how it goes."
The trial: `docs/queue/` (README, next.md, decisions.md) on main, which Project Claude and both lanes may commit to directly with
`[skip ci]`; a plain-English brief for Small and Medium work, the seven-field contract for Shared tier only; the lane fixes its
own change's faults, small faults in files its task touches and understood check failures, and stops (writing decisions.md)
only for content or maths, Jon's voice, data, money or new collection, uncovered shared files or in-flight work of the other
lane, or a failure that survives two genuine fixes; start-up failures are re-run; a lane may fix a small fault in a game the
other lane last changed. Jon reviews the trial after a few days.

## FREE-TEXT: typed algebra answers (Jon, 10-15 Dec 2026)

Jon, 10 Dec 2026: "we definitely want more games to have free text entry rather than multiple guess". 14 Dec, 23:56: build the shared input now, with The Bracket Factor as the test, unlisted until he plays it. 15 Dec, 09:04: "expand" accepts uncollected terms, "expand and simplify" does not. 15 Dec, 09:07: spec approved.
The reason: The Bracket Factor faked typed algebra with bracket-shaped number boxes, which give the answer's shape away, with its x and brackets as plain text and no keypad; every game that should take a typed expression had the same gap. So the parser and marker live in one shared file (§7.1.7), and the game is its first adopter, not the place the parser lives. Stage 6 gets its leaderboard with this build.

## SMART-GUARD (Jon, 16 Dec 2026)

`merge-pr.py` (a'') refused a PR whenever main gained any merge after the PR's Gate or phone-fit run began. With a ~35-minute
phone-fit run and the home lane merging docs, that refused #1078 five times on 15 Dec 2026, each time for a merge that touched
nothing the PR's checks read. (a'') now judges the merges: it lists the commits on main the branch lacks (compare, skipping
the queue-only skip-marker commits `newest_merge` already passes over), and for each stale run reads only those from that
run's creation on. The run stands unless (a) a merge changed a file a check of this PR reads (the ci-deps map for the
verifiers the Gate selected) or a file the PR changes, (b) a merge changed a CI file or a path in no known area, (c) the PR ran
every verifier and main changed anything, or (d) anything could not be read: a failed or truncated compare, more than 300
files, a checkout that is not at the PR's head. Phone-fit goes stale when a merge changed a shared path or a game the run
measured; a PR that measured nothing never does. The log line is "main gained N merge(s) since this PR's checks began; none
touches what its checks read".

One reading, kept strict on review (Project Claude, 16 Dec 2026): the always-run site checks (check-theme, check-meta ...) and the selective verifiers that name many games (apply-start-art.py) count another game's or room's own files like any other read, so a merge to another game's page makes a game PR's Gate stale. Judging them page by page would be an assumption beyond ci-deps.py's map; it is a follow-up there, not here. An "always runs" selection is not a reason on its own: a verifier counts only where it reads a file of the PR and a file of main. `--override` still never waives (a'').

## PER-PAGE-DEPS (Jon, 16 Dec 2026)

SMART-GUARD kept the page checks strict, so any game's merge still sent every other game's PR back: 20 selective verifiers and 3
always-run checks read both pages (fermi-lab against equatle). Most judge each page alone, but the map could not say so. A check
now declares it in its own header, `# ci-deps: per-page`, carried by ci-deps.py's map (`per_page`); it selects nothing and adds no
input. `overlap_gate()` then drops another game's or room's own files for that check, with one limit added to the contract's:
only while every file of the PR that the check reads is also in a game's or room's own folder. A PR that changes a shared file
(theme.css) the check reads stays strict, because the new shared file would otherwise meet the other page's new version nowhere.
The log line names the merges passed over. Audited by reading the 23 checks (17 declared): declared apply-start-art,
check-aa-everywhere, check-analytics-fields, check-answer-inputs, check-answer-logging, check-dash-minus, check-fraction-input,
check-level-logged, check-name-inputs, check-page-bar, check-scroll-reveal, check-start-back-link, check-start-mount,
check-teacher-invite, check-theme, test-initials-overlay, test-level. Left undeclared: check-levels (a game's verdict reads other
pages' links and cards), check-question-id (a shrink-only warn list and a global bank decode), check-ugh-stats (a launch-date
table over every game), check-download-labels (the plant page is chosen from other pages), and, doubtful, check-aa-flag (its
page's script may load another game's) and check-webkit (a known-failure state file). The audit table with deciding lines is in
the PR body.

## CI-SPEED (Jon, 14 and 15 Dec 2026)

The reason for §7.8's selective runs. #1068 (eight docs files) selected four verifiers, yet its run started all 186 content jobs:
`ci-groups.py` built the matrix from every group whatever `ci-deps.py` selected, and each empty job still queued for a runner, pulled
the image and checked out (20 min 29 s wall, 3 min 47 s of it the Plan job). Every push to main then ran everything again, about
6.4 runner-hours and 4 to 25 minutes a merge, and each lane's next merge waited on it. Jon, 14 Dec: a daily overnight check is an
acceptable compromise, one day of a fault is not the end of the world. Now: `ci-groups.py` keeps only groups holding a selected line
and writes `selected_count`; with none the content job does not start (`if: selected_count != '0'`); the Gate (`scripts/ci-gate.py`)
excuses that skip only when `selected_count` is 0, so a content job skipped or cancelled for any other reason still fails it. A push
selects from its own change (`ci-deps.py --push`; a CI change, an unknown path, a two-parent HEAD, an unreadable parent or a forced
push runs everything; a push carrying several commits diffs from the event's `before`, a superset of HEAD^1). The full run is the
nightly: a `schedule` (01:47 UTC), which GitHub may start late, plus an optional manual `workflow_dispatch` on main (Project Claude's scheduled task); both count as full runs;
`merge-pr.py` (b'') refuses while main's newest completed full run is red and warns after 36 hours without one. The Plan job builds ci-deps' dependency map once now: `ci-groups.py --check` is given the Select step's selection (`--run-all`, `--selected`) instead of building its own (about 5 minutes on 15 Dec, which with the self-test and the worst-case test took a PR's Plan past its 10-minute limit and got it cancelled). Side effects: the
the Answer lock groups still run on every change (Jon, 15 Dec 2026): a first version selected them like the content groups, but
`ci-deps.py --files games/split-it/index.html` did not select `check-answer-lock.py` (nor 3-gon-line-up or 52dle), because it
reads the roster at run time and so has no per-game dependency to derive; `selected_matrix` always keeps them and counts their
lines in `selected_count`, so a docs-only PR starts the ten lock jobs (todo CI-DEPS-RUNTIME); the timings job records only a run that ran every line, so the nightly (scheduled or manual) commits timings; the
nightly schedule enforces the answer-counts freshness check (`--check` in a scheduled run only) again daily.

## LOCAL-BROWSER-PIN: local layout figures need CI's Playwright (15 Dec 2026)

CI measures layout in Microsoft's Playwright image at the version pinned in `requirements-ci.txt`. A different Playwright brings a different Chromium and text can wrap differently: on 11 Dec 2026 Surd Simplifier's 944 px fold failure could not be reproduced in Chromium 158 against CI's 153 (the prompt of `alevel[16]` wrapped to a fourth line in 153 only). `scripts/local_browser.py` compares the installed Playwright with the pin and prints "matches", "differs" (local fold figures are a guide only) or, where the pinned Chromium cannot be downloaded (as in the cloud session, where cdn.playwright.dev is refused), says so and points to the Gate. `measure-phone-fit.py` and `measure-large-screen.py` print its line once at their start. It reports and never fails a run; the PR's phone-fit stays the judge.

## AA-EVERYWHERE (Jon, 15 Dec 2026)

Why: the Aa button was not the same thing on every page. Complex Converter had none, the escape rooms and The Perfect Prank used Verdana, and Spot the Error and Word Problem Decoder carried a second, older button (`#a11yBtn`, class `dyslexia`) beside the shared one. Now: every listed game, every live escape room (and its teacher page) and The Perfect Prank has exactly one Aa toggle, and with it on the body text is OpenDyslexic, with wider letter, word and line spacing than with it off. The shared layer is `schools/assets/opendyslexic.css`: under `body.accessible` and `body.accessible-mode` it sets letter and word spacing (0.03em and 0.06em, from `--aa-ls` and `--aa-ws`) and the line height `--aa-lh` (1.8). The line height reaches only paragraphs and list items (at no specificity: any page rule wins) and the intro blocks (`.start-sub`, `.start-desc`, `.menu-info`, `.lede` and the like, which are not fitted to a fold); a block with a line height of its own keeps it, because many games' Aa screens are fitted to a 320 px fold and a first version that set 1.8 on every block failed fourteen games' own fold checks. A page with a tight fold sets `--aa-ls`/`--aa-ws` (Cast Away, MaffsCards) or `--aa-lh` on its own container, never a loose `line-height` on a block. An inline `style="line-height:..."` must read `var(--aa-lh, <its own>)` or it defeats Aa. Escape rooms keep their own wider spacing (engine.css, `--aa-lh:1.85`). A page whose Aa phone-fit would worsen sets a smaller `--aa-lh` in its own rule: a known-failure entry that gets worse is a fault to fix, never a list entry. `scripts/check-aa-everywhere.py` (CI, four shards) measures all of this in Chromium on every page and plants four faults to prove it catches them (a second button, no button, no font rule, no spacing). Not covered: the root `the-6-ps/index.html` (not in the roster, no toggle: it is the one `check-aa-flag.py` reports); `analytics.js` still lists the old `dyslexia` class.

## SHARED-APPROVAL: Shared tier no longer waits for Jon's "merge" (Jon, 15 Dec 2026)

Jon, 15 Dec 2026, 16:47-16:48: the wait for his "merge" on Shared-tier PRs held a lane for hours for what Project Claude's review already
settles. Now a Shared PR stops at Gate green, Project Claude reviews the diff and writes "#N approved" in docs/queue/decisions.md, and the
lane merges (merge-pr.py as for every tier). Jon is still the gate for listing or unlisting a game, new data collection, deleting data and
spending money. The rule is in AGENTS.md (Checks) and docs/agent-workflow.md §2-3; docs/queue/README.md carried it first.

## CLOUD-FOREGROUND: the cloud lane watches its merge in the foreground (Jon, 20 Dec 2026)

Twice the cloud lane's background merge watcher stopped when its session went idle, and a green PR sat unmerged (#1166 lost 11 hours, with BEAD-NUDGE behind it). So the cloud lane runs `merge-pr.py --watch` in the foreground and does not end a turn or go idle with its PR unmerged. The rule is in AGENTS.md.

## PLAN-SPEED (Jon, 15 Dec 2026; cloud lane, 16 Dec 2026)

Why: an ordinary pull request's Plan job took about 4 minutes (a gate PR 12 or more, cancelled at 10, then given 15), and Jon: "we're leaving no wiggle room, and it's slowing all merges down." The brief blamed the checking system's own self-tests. Measured, they were not the cost: on 16 Dec 2026 the whole selection self-test took 20 s and the other self-tests 2 s, against a dependency map of 190 s (CI: the selection step was 218 s, 175-221 s over four runs). `ci-deps.py` parsed and walked every imported module once per verifier (`bank_common.py` is imported by about 200: 3,787 parses of 690 files) and scanned each page once per verifier that loaded it (95,230 scans). Now the map reads each file once per process (`_script_facts`, `_page_ops`: pure functions of the file, keyed by its size and modification time, so a test that rewrites a file sees it) and replays what it found: 190 s to 6 s, byte-for-byte the same map for all 257 scripts (compared on 16 Dec 2026, before and after), no selection rule touched. The same fix serves the worst-case test (it loads ci-deps.py) and the PR-budget job. The Plan's limit is back to 10 and the PR-budget job's to 5.

An ordinary one-game PR's Plan is now about 40 s of work (checkout 11, pip 5, selection with its proofs 11, groups 3), and a gate PR adds the worst-case test, about 10 s. The proofs still run on every change: skipping them for non-CI changes would save about 12 s of 40 and add a rule that decides which faults reach main unchecked, so the contract's split of proofs into logic and data kinds was not built (PR body; Project Claude decides).

The PR-budget job judges a selected line at the larger of main's median and this run's time. A runner's noise tipped Growth and Decay (135 s on a 126 s median, #1086) over the per-line limit. Measured on `scripts/ci-timings-regions.json` (16,617 timed runs of lines of 30 s or more, run time over main's median): p50 1.01, p75 1.08, p90 1.23, p95 1.34, p99 1.50. `VARIANCE` (ci-groups.py) is 1.35: a run time within 1.35 times the median is judged at the median; beyond it, at the run's time, as before. A real slowdown of more than a third still fails on its PR.

## FLAKE-UPLOAD (Jon, 16 Dec 2026)

#1109's Gate failed only because a Tier 3 shard's artifact upload timed out (its play-through had passed, 36 PASS, 0 FAIL). The one
automatic rerun (CI-IMAGE) covered only start-up steps, so a lane re-ran by hand, which AGENTS.md does not allow. `startup_failure()`
in merge-pr.py now also accepts a failed job whose first unsuccessful step is one of the workflows' two `actions/upload-artifact`
steps (`UPLOAD_STEPS`: "Save this group's timings" in check-site.yml, "Upload the full report" in phone-fit-full.yml, by the names
the jobs API gives them). "First unsuccessful" is the whole test: every step before it, the checks included, passed; an upload that
failed after a failed check is red, because the check's failure is the real one. The one-rerun limit (run_attempt 1), the
refused-403 line and the `flake: re-ran ...` line are unchanged, and a second upload failure is red. If a workflow renames either
step, `UPLOAD_STEPS` must follow it (the rerun then simply does not happen, and the failure reads red as before).

## FLAKE-CONN-CLOSED (21 Dec 2026, queue item)

Tier 3 failed a whole run on "question 1 threw: Failed to load resource: net::ERR_CONNECTION_CLOSED" four times in the 1,215 check-site runs since 20 Nov (expected-damage
on main, 21 Dec, and on a pull request, 20 Dec; truth-buster, 9 Dec; distinctly-average, 5 Dec; the 144 runs that ended red searched for
it, so a run that passed on a re-run is in the count only where someone said so): one resource, one game, never the same game. The message carries no URL, so which resource it
was could not be told. What was shown: the stub server is not the cause (400 page loads at 8 workers, zero failed local requests),
and tier 1 already treats the same event, an external resource that does not arrive (the CDNs the guard lets through: KaTeX,
Google Fonts, the Firebase SDK), as a WARN naming the URL, while tier 3 failed the run on it. `play_one` now reads the console
message's location: a failed resource fetched from outside this machine is a WARN ("external resource: ... (url)"), as in tier 1; one
fetched from the local server still fails, now naming the URL; every other console error is unchanged. This is a rule about whose
fault a failed fetch is, not a retry. If the next hit is a local URL, the message now says so and the cause is the server's. The
self-test is `--tier3-lock-selftest` (two planted images: an unreachable CDN host must come back WARN with the page played to the
end, a missing local file must FAIL).

## LEVELS-ONE-TABLE: the site's levels live in one table (16 Dec 2026)

Reason. The site's level vocabulary was kept in at least eight separate copies, so adding a level meant editing each by hand and a missed copy failed silently. `scripts/roster-levels.json` now has a `levels` object, the one table: for each level key (year6, ks3, gcse, core, alevel, alevel2, further, level3, level4, and the alias l4) its display label as the site shows it, its order (youngest first) and its palette (light for every level, Jon, 11 Dec 2026). `scripts/bank_common.py` `site_levels()` reads it.

Copies found, and what happens to each. They read the table: `scripts/check-level-logged.py` SITE_LEVELS, `scripts/check-theme.py` LIGHT_LEVELS and DARK_LEVELS (by roster label, lower-cased), `scripts/audit-register.py` LEVEL_RANK (the order; L3-only entries now rank after Further, where they ranked as unknown before). They stay, because the map means something else: `scripts/check-meta.py` LEVEL_WORDS and ORDER (teacher search words, where "A-Level Year 2" is "A-Level" and Year 6 is never shown), `scripts/check-resit-page.py` (the Essentials labels Starter and Foundation) and `scripts/check-ugh-stats.py` ('higher'). They cannot read JSON, so `scripts/check-level-table.py` (CI) reads them as text and fails when they lack a table level or name it differently: `schools/assets/firebase-leaderboard.js` LEVEL_NAMES (its board keys such as q20 are ignored) and the leaderboard hub's `allLevels` pill list in `leaderboards/index.html`. The hub shows no pill for alevel2, level3 and the alias l4, so the check lists them in PILLS_NOT_SHOWN with the reason; a level in the table with neither a pill nor an entry there fails. LEVEL_LABELS in firebase-leaderboard.js is frozen history ("as it stood when levelKey was added") and is neither changed nor checked.

Adding a level is now one row in the table, the roster label in `labels`, and whatever `check-level-table.py` then names.

## MAFFSREKENREK: one on-screen rekenrek (17 Dec 2026)

Reason. Every game of the Reception to Year 2 strand (NCETM Mastering Number, on a classroom touch screen) needs a rekenrek, so the component is shared from the start: `schools/assets/rekenrek.js` and `rekenrek.css`, `MaffsRekenrek`, inline SVG, no dependencies. Two rows of ten beads (one row if asked), beads 1 to 5 red and 6 to 10 white, in site.css's tokens (`--tomato` and `--white` on the `--ink` frame; red against the frame 4.94:1, white 16.62:1), rows clearly separated, the frame filling the container the game gives it.

The tap rule. Each row has a value v (0 to 10): beads 1..v sit on the left, the rest on the right, starting at v = 0. Tapping (or dragging, ending on) bead i of a row makes v = i if i > v, else v = i - 1: one push, never one bead at a time. Beads slide in 220 ms, and not at all under `prefers-reduced-motion`. Every bead's tap area is at least 44 px tall and as wide as the bead pitch (taller on narrow screens, never into the next row's), for touch, mouse and pen.

API. `create(el, {rows: 1|2, interactive})` returns `set(top, bottom)`, `get()` ({top, bottom, total}), `onChange(fn)` (a person's taps and drags only, never `set()`), `cover(row, from, to)` and `uncover()` (a cloth over beads, for "how many are hiding?"), `flash(top, bottom, ms)` (show, then clear to 0; locked meanwhile; returns a Promise), `lock()` and `unlock()`, `pairs(n)` (top ceil(n/2), bottom floor(n/2)).

Proof. `scripts/verify-rekenrek.py` (CI) drives the component on `scripts/fixtures/rekenrek.html` (not a public page) at 1920x1080, 1366x768 and 375x667: every tap from every state in both rows with the other row untouched, a drag, a pen tap, set/get for every pair and `pairs(0..20)`, tap areas, bead colours, motion, `onChange`, cover, flash, lock; `--selftest` plants a tap that moves one bead, a tap area too short, values not kept to 0..10, a tap that does not step back, and a slow slide, and all five are caught.

BEAD-NUDGE (Jon, 19 Dec 2026; cloud lane, 20 Dec). `rk.nudge(row)` and `rk.stopNudge()` prompt a child who has not started: the beads still on the right of the row bob together (a CSS animation of each bead group's own `translate`, so the bead's structure is untouched) and a pointing hand rests at the wire's right-hand end, pointing along the wire, never at one bead. Under `prefers-reduced-motion` nothing moves: the hand stays and a soft dotted ring marks the row. It never changes a value or fires `onChange`, the hand and ring take no taps (`pointer-events: none`), and it ends on any press on the rekenrek, on `lock()`, `set()`, `cover()`, `flash()` and `stopNudge()`. `scripts/verify-rekenrek.py` plays all of that (and plants a nudge that moves a bead, a hand that takes taps, a nudge that outlives set() or a press, a hand that follows the beads).


BEAD-LOOK (Jon, 21 Dec 2026, option B of Project Claude's mock; cloud lane). The rekenrek is a light wooden frame (#e3b77c, a darker #a8743a edge) with a dark brown wire (#6b4a2a) behind the beads, not the near-black `--ink` frame; this replaces the 4.94:1 and 16.62:1 figures above. Reason: the drop shadow was black on a near-black frame, so it never showed; the white bead's gradient (#ffffff to #fffdfa) had no midtone, so it was flat and its highlight vanished; the end bands read as pegs. Each bead is a four-stop radial gradient (red #ffb3a3, #ef5843, #a82a18, #7d1d10; white #ffffff, #f6f1e8, #cbbfab, #9a8c76), a soft brown shadow (#5a3a1c, .28), a white highlight (full on white, .7 on red), and no bands. Contrast against the frame is no longer a pass mark: the rim and the shadow carry each bead off the wood (white bead's rim 1.77:1, middle 1.65:1; red middle 1.84:1, rim 5.51:1), and `verify-rekenrek.py` reports the figures, failing instead on a white bead whose middle stop is not a visible step from its lightest, a rim as light as its top, a shadow that does not show, or the bands returning. Size, spacing, taps and behaviour are unchanged.
## MAFFSSPEAK: one on-device read-aloud voice (17 Dec 2026)

Reason. Sums in Disguise and Some Thingies each kept an identical copy of the read-aloud code, and every game of the Reception to Year 2 strand would have added another. `schools/assets/speak.js` is now the one copy, `MaffsSpeak`, with its rules unchanged: only a voice whose `localService` is true is used (made on the device; nothing is sent or stored); en-GB first, then any English, then any local voice; the voice is picked again on `voiceschanged`; speech is hushed on `pagehide`; with no speech or no local voice the speaker button is not shown. API: `MaffsSpeak.init({button})` (shows the button only when a voice exists, and keeps it right when voices arrive), `available()`, `onChange(fn)` (called when the answer to `available()` changes), `say(text)`, `hush()`. A game loads `speak.js`, calls `init`, and keeps its own `toRead()`. Both games moved onto it with the same wording and the same button behaviour; no student-visible change.

BEAD-NUDGE (20 Dec 2026): `say(text, {onEnd: fn})` runs fn once when that line has been said, by a recording (the last of a line's parts) or the device voice; with no voice, no recordings or no text it runs on the next tick; it never runs for a line hushed or replaced before it ended (a turn guard, since browsers fire `error` for a cancelled utterance). A call without `onEnd` is unchanged. Lend Me a Fiver starts its 5 s idle nudge from the `onEnd` of the last line said for a question. Its one instruction line ("Push the beads, then press the tick.", the constant INSTRUCTION, once per run on a bead stage's first question, the teacher's voice) has no recording yet: todo VOICE-INSTRUCTION.

BEAD-NUDGE-TIMING (21 Dec 2026): `MaffsSpeak.speaking()` is true while a recording plays or loads, a line waits in the queue, the device voice is speaking or has a line pending, or within 300 ms of a line being handed over; `MaffsSpeak.whenQuiet(ms, fn)` runs fn once speaking() has been false for ms in a row (anything said meanwhile starts the count again) and returns a cancel function. The device voice's `onEnd` is no longer believed on its own: while the engine still says it is speaking, with nothing queued behind the line, the line is not over (15 s cap). Reason: Jon, playing #1193, saw the nudge before the device voice had begun the instruction; some engines (Android Chrome among them) report a line's end early, and a plain 5 s timer armed from that event ran out with the speech still to come. Lend Me a Fiver now waits with `whenQuiet(IDLE_MS)`, so the nudge shows 5 s after the speech stops, whatever the engine reports. A page that waits "N seconds after the speech" uses whenQuiet, not onEnd plus a timer.

## THREE-LEVELS: reception, year1, year2 join the table (17 Dec 2026)

MN-CORE PR 2. `scripts/roster-levels.json` gains reception ("Reception"), year1 ("Year 1") and year2 ("Year 2") in `levels`, youngest first (so every older level's order moved up by three), palette light, and `labels` gains "reception", "year 1" and "year 2". `schools/assets/firebase-leaderboard.js` LEVEL_NAMES names them, and `scripts/check-level-table.py` lists them in PILLS_NOT_SHOWN (no leaderboard pill, and no index.html filter chip, until the first listed game: Jon's call at listing). Their colours (§3.1, `schools/assets/site.css` --rec, --yr1, --yr2) were measured against white text and the cream page. No game declares them yet and nothing a student sees changes.

## GAME-WIDTH: one game column in theme.css (18 Dec 2026)

Reason. Each game page set its own column width (`.container` max-width based on 760px on 39 pages and on 720px on 20, the rest 560 to 1500px, and 25 with an inner `.panel` capped at 600 to 700px), and `large-screen.js` zooms only a window of 1500px or more, so on a laptop, a classroom screen under 1500px or a tablet in landscape a game sat in a strip about half the window wide (Jon, playing The HC Factor, 16 Dec 2026: "needs to use more screen space"; he asked for every game at once). The same decision, made separately in about 75 pages, is one rule: `theme.css` holds `--game-width` (`min(1100px, 100%)`), the container and panel rules and the 70ch reading cap behind `<html data-game-width>`; `scripts/check-game-width.py` (CI, four page plants and a theme.css plant) holds a page that opts in to linking theme.css and to setting no width of its own.

Why opt-in. A rule on every `.container` would have widened 118 pages in one PR with their phone fits and large-screen needs unmeasured, which §7.5.1 forbids (migration is per game, never by sweep). PR 1 is the rule and The HC Factor as the pilot; the migrated games follow about 15 a PR, and a game still on NOT_YET takes the width inside its own NEW-LOOK-REST batch. Reading text stays on the left edge, not centred: centred paragraphs under a left-aligned label ("How it goes") read as two columns.

## VOICE-FILES: recorded voices for Lend Me a Fiver? (19 Dec 2026)

Reason. The device voice was flat (Jon, 18 Dec). Every line the game can speak is now an MP3 under `games/lend-me-a-fiver/voice/`, made once by `tools/voice/generate.py` (Google Gemini-TTS, `gemini-3.1-flash-tts-preview`, en-GB; teacher Pulcherrima, Rekencorn Umbriel; Jon's mood prompts are in the script and the manifest). `MaffsSpeak.init({manifest})` plays the file for a line and mood and falls back to the device voice for any line with no file or a file that will not play; pages that pass no manifest are unchanged. The files are static, so a player's device sends nothing and nothing new is collected.

Making them. Run by hand on Jon's machine only. Gemini voices refuse a plain API key, so the script uses Jon's own `gcloud auth application-default login` token and takes `--project`; revoke the sign-in after a run. A file's name is a hash of model, voice, mood and text, so only new or changed lines are made again, and `verify-lend-me-a-fiver.py` fails a line with no current recording. "Well done!" is one recording played before the explanation.

One kept recording (Jon, 19 Dec). The API refuses "Take your time. Unicorns are never in a hurry." with the current encourage prompt, so that file is the one made with the prompt's earlier wording. `EARLIER` in the script names it, the manifest notes it under `earlier`, and it is never made again. With one star the game says "You got 1 star."

## FERMI-NO-HINTS: nothing in Fermi Lab can be read off the screen (19 Dec 2026)

Reason (Jon, 18 Dec). Hints were free and handed over answers, and conversion factors are not estimates. No step in any tier has a hint. A scored step is never a unit conversion: the item lists it under `convert` and the game applies it in a locked "Converted" row. `chainProduct` in the page and `model_product` in the verifier are the only places a chain is worked out. `verify-fermi-lab.py` tests the property (READABLE, CONVERSION, NO HINTS), not a phrase. A page with no level starts at Core Maths.

## UPDATES-UNLISTED: an unlisted game is not announced (20 Dec 2026)

Jon, 13:56: "an unlisted game is showing on the what's changed, we have not announced this game". The rule that a student-visible change adds an /updates/ line had no exception for unlisted games and nothing checked it; two lines named Lend Me a Fiver? and The Bracket Factor. Both removed. `check-updates-months.py` now fails a line that links or names a game in the roster's Unlisted section, except those listed before (`LISTED_ONCE`).

## UPDATES-DATE: an /updates/ line carries the date its PR merges (22 Dec 2026)

Jon, 21 Dec 2026, 17:12. Three PRs written on 20 Dec (#1197, #1198, #1200) merged after midnight, so their lines said 20 Dec and the day's changes looked like yesterday's; Project Claude corrected the dates by hand. AGENTS.md now says the merging agent sets the line's date to the UK date of the merge before running merge-pr.py, keeping the month section right (check-updates-months.py already fails a line outside its month). No check was added for "a line dated before the PR's first commit": the merge day is in the future when the checks run, and CI's shallow checkout holds no reliable first-commit date, so a check could only guess; the rule is a habit, like the other dated lines. Listing a game on a later day than its look sign-off is the same rule (BRACKET-LIST, #1216: "Look signed off 2026-12-20" stays, "Listed" takes the merge day).

## UPDATES-PLAIN: What's changed says what changed, never what the artwork looks like (2 Jan 2027)

Jon, 1 Jan 2027, 20:24, on the Prime or Composite entry: "not really the wording we should use". The rule asked for plain words but not for whose point of view, so each look PR described its own scenery (a glowing sign, a brick wall, a kerb and a skateboard). The reader of /updates/ is a student or a teacher, so an entry says what is different for them: the questions and scoring are the same, the Aa button still gives the plain version, a game waits for Next. It does not describe the artwork. One or two sentences. The same kind of change on the same day shares one entry and a later PR of that kind adds its games to it (a new look; the working after a right answer). Wording and rule approved by Jon, 2 Jan 2027, 07:58. The thirteen 1 Jan look entries became one, a 2 Jan entry covers the four games of #1447, and the working-after-a-right-answer lines became one 2 Jan entry.

## NIGHT-FLAKE: one rerun of a red full run on main when nothing it checks has changed (Jon, 23 Dec 2026)

Jon, 23 Dec 2026, 09:58 ("yes please"), after "another night of zero activity". Main's nightly full run 51221843428 (01:48) failed: two jobs died in start-up and `verify-rekenrek.py --selftest` missed its plant, with rekenrek.js and the verifier unchanged since the green full run of 22 Dec. merge-pr.py then refused every merge, and AGENTS.md allowed a rerun by hand only on `needs Jon:` or Jon's word, so the overnight lane stopped with #1233 green and unmerged until the 07:51 scheduled run passed. The cause was a race in the verifier (REKENREK-FLAKE), not a fault in a game.

The rule: when main's full run is red and none of the files its failing checks read (the check, its page and its shared assets, as ci-deps.py maps them) changed since main's last green full run, any lane may rerun its failed jobs, or dispatch one full run, once. It writes the run and the failing check in docs/queue/decisions.md and adds a docs/todo.md row to fix the flake at its root, so a rerun never hides it. If the rerun is red again, or anything those checks read did change, the lane stops for Jon as before. Two reruns are never made for one red run.

Its own commit taught a second lesson (23 Dec 2026, 10:54, home's report): the rule went to main as c6422df with a skip marker and touched AGENTS.md and canon, outside docs/queue/, so merge-pr.py rightly took it as main's newest merge (MERGE-GUARD-QUEUE passes over only queue-only skip commits) and refused every PR until a commit with a run of its own landed. This commit, without a marker, is that run. Project Claude pushes a skip marker only on a commit that touches docs/queue/ alone; anything else goes to main unmarked, so check-site runs on it. Widening the pass-over to all of docs/ was considered and refused: checks read canon and AGENTS.md (check-context-size.py among them), so a change there must be checked.

## KEEP-GOING: re-read the queue before each task; a report does not end the turn (Jon, 23 Dec 2026)

Jon, 23 Dec 2026, 18:24 ("yes please"). Two slips the same day. The home lane ended its turn after reporting #1234 and #1235 with work queued and nothing blocking it (Jon had seen the same habit before: "you've gone to sleep again?"). Then, asked to carry on, it began rebuilding #1225's branch from its own memory of the queue, though the cloud lane had merged #1225 at 13:46 and TEST-ASSETS-LOCAL at 14:18. A promise in chat does not outlive the session, so the rule is in AGENTS.md: before each task a lane pulls main and reads docs/queue/next.md and the open PRs, and a report is a handover line, not the end of a turn. The lane stops only for a stop rule (AGENTS.md's list, a contract's STOP IF, a Shared PR at Gate green waiting for approval, or Jon).

## AWAIT-APPROVAL: a Shared PR waits for its approval in the foreground; Project Claude reviews on a schedule (Jon, 23 Dec 2026)

Jon, 23 Dec 2026, 19:57: "this is where we are failing, it sits there waiting for me, when you've already answered in the docs." #1240 waited at Gate green after Project Claude had written "#1240 approved": a lane that ends its turn cannot see a file change, and Project Claude reviewed only when Jon wrote to it. Both halves now run without Jon. A lane waits for an approval as the cloud lane waits for a merge (CLOUD-FOREGROUND): in the foreground, polling decisions.md on main every 10 minutes for up to 4 hours, taking meanwhile only work that touches none of the PR's files, then merging. merge-pr.py gains `--await-approval` to do the polling (queue item AWAIT-APPROVAL, cloud, Gate file); until it lands, the lane polls by hand. A stop written for the PR ends the wait. After 4 hours with nothing, the lane writes decisions.md and takes its next item. Project Claude's review runs as a scheduled task every two hours, around the clock: it reviews each Shared PR at Gate green and writes the approval or the stop, and answers lane questions that do not need Jon.

APPROVAL-CARRY (27 Dec 2026): "approved at <sha>" also covers a later head when the only change since is merges of main. merge-pr.py checks that every commit back to the approved one, along the branch, is a merge whose other parent is on main; that the PR changes no file it did not change then; that each of its files has the same bytes; and that main itself has not changed those files since, so a merge that kept the branch's old copy cannot undo main's change unseen. docs/handover/ and docs/queue/ are left out of the file tests. Anything else, or anything that cannot be read, needs a fresh ruling, and a newer stop still wins. The Gate, phone-fit and freshness rules are unchanged.

## ASK-THE-QUEUE: lane questions go to decisions.md and are answered there, not by Jon (Jon, 24 Dec 2026)

Jon, 24 Dec 2026, 16:48: "why does the cloud lane keep doing this?", then "yes please". Twice that day (EXIT-CONTROL-SHELL, BACK-LINK-CLASS) the cloud lane stopped an item correctly, wrote decisions.md, then ended its turn asking Jon "shall I wait for your ruling?", while Project Claude's scheduled review (AWAIT-APPROVAL) had already answered in decisions.md. Nothing said who answers lane questions, and nothing had a lane look for the answer, so Jon relayed answers that already existed. The rule: a question that is not Jon's goes to decisions.md and is answered there by the hourly review; the lane takes other items meanwhile and reads decisions.md for an ANSWERED entry before each task (KEEP-GOING already has it pull main then). Jon is asked only what is his (listing or unlisting, wording in his voice, new data collection, deleting data, money, art approval, deploys, sign-ins), and a lane never ends a turn on a question to him otherwise.

## KEEP-BUILDING: a lane builds while its PRs wait, up to three open at once (Jon, 27 Dec 2026)

Jon, 27 Dec 2026, 19:39: "lanes are pausing all work whilst waiting for a green lane, surely the should continue working ... they should have a limit of things waiting to merge, but that limit should not be 1." CLOUD-FOREGROUND (20 Dec) and AWAIT-APPROVAL (23 Dec) told a lane to wait in the foreground, which cured idle sessions but made the limit one: a PR's Gate takes about 18 minutes and main's run after the merge about 18 more, so a lane built nothing for over half an hour per PR. AWAIT-APPROVAL allowed other work meanwhile, but a foreground command left no room for it.

The rule: at most 3 unmerged PRs a lane (the number is Project Claude's; Jon set the principle). A lane never idles while next.md has an item it may take and it is under the limit.
- **No overlap.** Two open PRs of a lane do not change the same game, shared asset or script. A shared asset and the pages it changes count as one piece of work.
- **Watchers.** Each PR has its own background merge-pr.py, run from that PR's own worktree, which stays at the PR's head until it merges: check_overlap() refuses a checkout that is not at the head. The lane reads each watcher's output between steps. A finished watcher is acted on at once: a merge is recorded, a red Gate or a stop is fixed before new building.
- **Order.** The oldest PR gets attention first. Merging stays one at a time: merge-pr.py already waits for main's run and re-runs a Gate only where main's changes overlap.
- **Handover.** Only the lane's oldest open PR edits its handover file; the others would conflict at the same line. Their entries go in the lane's next PR, as close-outs do. Until then the PR body is the record.
- **A session that may push only one branch** (some cloud sessions) keeps one PR open and up to two more items finished and committed in their own worktrees. It pushes the next as soon as the branch is free. It says in its handover what is built and not pushed.
- **When to wait.** At the limit, or with nothing left to take, the lane waits in the foreground. This replaces only the "one at a time" part of CLOUD-FOREGROUND and AWAIT-APPROVAL. Never ending a turn with a PR unmerged still holds.
- The scheduled overnight session keeps one PR at a time: nobody is awake to untangle a pile-up.
