## SMART-GUARD: a merge only sends back the PRs it could affect (lane: cloud; tier: Shared; take it straight after PLAN-SPEED, before new-look batches)

The contract (save it verbatim in docs/handover/contracts/ in the first commit):

```
SMART-GUARD. Cloud lane, Shared tier (merge-pr.py is a Gate file): stop at Gate green for Project Claude's review and Jon's "merge". Take it straight after PLAN-SPEED. From Project Claude, 15 Dec 2026. Jon, 16:07-16:45: stop merges blocking each other; it jumps the list.

TASK: Make merge-pr.py's freshness rule (a'') refuse a PR only when main's merges since its checks started could change what those checks found, instead of on any new merge.

ROOT CAUSE: check_fresh() (scripts/merge-pr.py:492-535) reads main's newest merge M and refuses when the PR's Gate or phone-fit run started before M's committer date (:530), whatever M changed. With two lanes merging, every merge sends every other open PR back for a full re-run: #1078 was refused five times on 15 Dec 2026 and needed a manual merge hold; a one-game PR and a docs PR reset each other although no check of one reads a file of the other. It also looks only at the newest merge, not at every merge since the run started.

CLASS CHECK: Architectural: one guard in the one merge route both lanes use (merge-pr.py), on every merge.

EXACT CHANGE:
1. The merges to judge: every commit on main that is not in the PR's branch (GET compare/<branch head>...main, or the merge base), skip-marker queue-only commits passed over as now (#1072). Their changed files, unioned. Unreadable (a failed or cut-off read, a list GitHub truncates, more than 300 files): stale, as now.
2. What the PR's checks read: ci-deps.py's dependency map for the verifiers the PR's own Gate selected (read from the run's Plan output, or recomputed from the PR's changed files with ci-deps.py exactly as the Plan did), plus the PR's own changed files; for phone-fit, the games its run measured and every shared path phone-fit-full.yml's "changed" job treats as all games.
3. Stale only when: (a) any judged file is read by a check the PR ran, or is one of the PR's own files; or (b) any judged file is a CI file (ci-groups.py's GATE_PREFIXES) or in no known area (ci-deps' run-everything rule); or (c) the PR's Gate ran everything (run_all) and main changed anything; or (d) anything in 1-2 cannot be read. Otherwise the Gate stands and the PR merges, and the log line names the merges passed over and why ("main gained 3 merges since this PR's Gate; none touches what its checks read").
4. The phone-fit run is judged the same way with its own inputs (2).
5. Nothing else in merge-pr.py changes: (a), (a'), (b), (b'), (b'') and the start-up rerun stand; --override still never waives (a'').
6. Selftest cases, each a fixture: a one-game PR and a docs merge on main: merges; two PRs on the same game: stale; main changes a shared asset the PR's verifier reads: stale; main changes .github/ or scripts/ci-*: stale; the PR ran everything: stale; three merges since, one overlapping: stale, naming it; a compare read that fails or is truncated: stale; a queue-only commit: passed over (as #1072). Plants, each caught: an overlap ignored; only the newest merge read.
7. AGENTS.md: the MERGE-GUARD line updated to the new rule in at most 300 bytes; canon §7.8.3 and §12 (SMART-GUARD: the reason, 15 Dec 2026's five refusals).

DO NOT TOUCH:
- ci-deps.py's dependency rules (read them, do not change them); the Gate's own judgement; phone-fit-full.yml; the nightly run and its refusal (CI-SPEED);
- games, shared assets, canon §0, docs/queue/.

SUCCESS CONDITION:
- After merge, a one-game PR whose Gate started before an unrelated merge (another game, or docs) merges without re-running; a PR overlapping a merge is still refused with the overlap named;
- the selftest passes with its plants; the Gate on this PR is green; the first real pass-over appears in a lane's merge log and is quoted in the PR.

STOP IF:
- the PR's selected verifiers cannot be read reliably from the run or recomputed identically: report how close you can get and stop for a decision;
- the rule would pass a PR whose checks read a file a newer merge changed (any case where (3) is narrower than the checks' real inputs);
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
```



Closed: merged 16 Dec 2026 as 10419c0 (#1096), by merge-pr.py --watch, on Project Claude's approval after two changes (_own_game removed; the rule added to canon 7.8.3); main's run 49753409786 success.
