# GRAVITY-TIDY (contract, verbatim; Amendment 1, received 4 Dec 2026, replaces the whole contract sent at 14:12, on which the lane stopped before any edit)

GRAVITY-TIDY (Amendment 1: replaces the whole contract sent at 14:12). Cloud lane A, the same session; continue on your local branch claude/gravity-tidy-179639362430874 from main badb0b0. Tier: Small: merge on green with merge-pr.py (no hold). Lane B may be running QUESTION-ID-SURVEY (#992) or UNLIST-CURLING-FRICTION: no shared files except docs/handover/cloud.md (your own entry; keep both sides when merging main in).
From Project Claude's review of #991, 4 Dec 2026 13:37-14:00; Jon, 13:59 ("if it's dead, remove it, we try and keep our code clean please"); Jon, 14:00, on the other OPEN items (Higher Power's "g ≈ 9.81" card left as is; Curling Friction being unlisted in lane B). Amendment 1 (14:19, the lane's stop, confirmed by Project Claude in the repo): the "∫ 9.81 dt" item is in Integration Duel's Level 4 bank, not A-Level (games/integration-duel/index.html: the alevel bank closes at :787, level4: [ opens at :789, the item is at :797-798; the page serves QUESTIONS[currentLevel], :926). Level 4 takes 9.81 under SR-37, so the item already conforms and stays as it is. Jon's 14:00 "yes, with reservations" was given on that false premise (Project Claude's and #991's misreading), so it does not apply.
Recommended: Claude Code, Sonnet, medium effort. One dead line removed, and the gravity check's classification corrected to match the code.

TASK: Remove SUVAT Selector's unused gravity constant, and correct scripts/check-gravity.py so it classifies Integration Duel's "∫ 9.81 dt" as the Level 4 gravity item it is (held at 9.81), with no stale entry left for the deleted constant.

ROOT CAUSE: Shown (main badb0b0): games/suvat/index.html:271 declares const g = 9.8, which nothing reads (the lane confirmed it is the only g identifier outside question text). scripts/check-gravity.py:85 classes Integration Duel's item 'other' with a reason calling it A-Level, which is wrong: the item is in the level4 bank (:789-798). scripts/check-gravity.py:92 carries an 'other' entry for SUVAT's const g = 9.8, which goes stale once the constant is deleted.

CLASS CHECK: Local: one dead declaration in one page; two entries in one check. The class (g values site-wide) is held by scripts/check-gravity.py from #991; this task makes that check's classification match the code, so it stays the single authority.

EXACT CHANGE:
0. Close-out of GRAVITY-RULE (#991) in your first commit, per AGENTS.md's cloud close-out rule: git mv docs/handover/contracts/2026-12-04-gravity-rule.md docs/history/contracts/; in your cloud.md entry replace #991's "Next: the PR; merge on green" with: squash-merged as 734dedf by merge-pr.py, first attempt, exit 0; main runs on 734dedf: check-site 47347978281, phone-fit-full 47347978170, pages 47347975084, each success on attempt 1; Record line as #991's lane reports it (or "wall n/a; review cycles 0; amendments 0; usage n/a" if none), and a note that #991's classification of the Integration Duel item as A-Level was wrong (corrected here). In the same commit save this contract verbatim as docs/handover/contracts/2026-12-04-gravity-tidy.md.
1. games/suvat/index.html: delete the unused const g = 9.8 at :271.
2. games/integration-duel/index.html: no change.
3. scripts/check-gravity.py: the integration-duel entry (:85) reclassified from 'other' to Level 4 gravity (the check's own form, e.g. 'gravity:level4'), with a corrected reason, so the check holds the item at 9.81; remove the SUVAT const g entry (:92). Its selftest still passes; add a plant if the selftest has none for a Level 4 entry outside the four mechanics games (the Integration Duel item at 9.8 caught).
4. Lane A's cloud.md entry; merge on green. No /updates/ line.

DO NOT TOUCH: Integration Duel's page; every other item in SUVAT; Higher Power's "g ≈ 9.81" card; Curling Friction (being unlisted in lane B); other games; Gate registration lines and timings files; lane B's files (docs/audits/, index.html, sitemap.xml, spec-map/, leaderboards/, the roster, docs/todo.md, updates/).

SUCCESS CONDITION: SUVAT has no unused g constant; check-gravity.py classifies the Integration Duel item as Level 4 gravity at 9.81 with a correct reason, has no stale SUVAT entry, and passes with its plants caught; GRAVITY-RULE closed out with the correction noted; merged on green; cloud.md entry written.

STOP IF: anything reads SUVAT's const g; the check cannot classify an item outside the four mechanics games by level without a wider change (report it).
