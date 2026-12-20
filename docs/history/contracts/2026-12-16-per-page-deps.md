PER-PAGE-DEPS. Cloud lane, Shared tier (ci-deps.py and merge-pr.py are Gate files): stop at Gate green for Project Claude's review in docs/queue/decisions.md. After NEW-LOOK-REST. From Project Claude, 16 Dec 2026; Jon approved the item, 16 Dec 09:05.

TASK: Let a check declare that it judges each page by itself, and let merge-pr.py's (a'') count another game's or room's own files as unread by such a check, so one game's merge no longer makes every other game's PR stale.

ROOT CAUSE: ci-deps.py's dependency map (dependency_map(), scripts/ci-deps.py:377) records only which files a check reads, not whether its finding on one page can depend on another page. overlap_gate() (scripts/merge-pr.py:698) must therefore treat any shared check that reads both the PR's page and the merge's page as stale. SMART-GUARD's review (16 Dec) refused to assume per-page behaviour inside the guard (_own_game, removed) because the checks had not been audited.

CLASS CHECK: Architectural: the fact belongs to each check, declared in its own header and carried by the one map every consumer reads (the Plan and merge-pr.py), not hard-coded in the guard.

EXACT CHANGE:
1. A new "# ci-deps:" token, per-page (beside any-page, scripts/ci-deps.py:74), parsed by ci-groups' header reader; dependency_map() adds "per_page": True|False to each entry. The token only narrows merge staleness; selection by the Plan is unchanged.
2. Audit every check that reads more than one game or room page (the selective verifiers a game page selects, and the always-run checks), by reading its code. Declare per-page only where its finding on page X provably uses nothing from another game's or room's own files (no counts across pages, no uniqueness, no comparison, no totals, no listing). Anything doubtful stays undeclared. Write the audit as a table in the PR body: check, per-page yes/no, the line that decides it.
3. merge-pr.py overlap_gate(): for a check with per_page True, a merged file under games/<slug>/ or escape-rooms/<room>/ (not escape-rooms/assets/) counts only when that slug or room is one the PR itself changes. Everything else in SMART-GUARD stands: shared assets, CI files, unknown paths, run_all, unreadable reads, phone-fit.
4. Selftest: ci-deps: the token parsed, an undeclared script is per_page False. merge-pr smart_cases: a one-game PR and a merge to another game's page, all shared checks per-page: the Gate stands; the same with one shared check not per-page: stale, naming it; a per-page check and a merge to the PR's own game: stale; a per-page check and a shared asset: stale. Plants, each caught: the per_page flag ignored (always strict is not a plant; always lenient is: every check treated as per-page); a cross-page check (check-meta's duplicate-title test, scripts/check-meta.py:351-354, or the one the audit finds) wrongly declared per-page is caught by a case.
5. Canon §7.8.3 one sentence and §12 PER-PAGE-DEPS (the reason, the audit's counts); AGENTS.md unchanged unless its MERGE-GUARD line becomes untrue.

DO NOT TOUCH:
- What any check tests or how the Plan selects verifiers; phone-fit's rule; the nightly run; games, shared assets, canon §0, docs/queue/.

SUCCESS CONDITION:
- The audit table lists every check named in 2, with yes/no and the deciding line;
- after merge, a one-game PR whose Gate started before another game's merge merges without re-running when every shared check it ran is per-page, and the log names the merge passed over;
- the selftests pass with their plants; the Gate on this PR is green.

STOP IF:
- a check's per-page status cannot be settled by reading it: leave it undeclared and list it; stop only if that leaves fewer than half of the 21 shared verifiers declared (then report the list for a decision);
- the rule would pass a PR whose checks compare pages (any declared check found to read across pages);
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
