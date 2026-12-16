# PLAN-SPEED (saved verbatim from docs/queue/next.md, 15 Dec 2026)

```text
PLAN-SPEED. Cloud lane, Shared tier (Gate files): stop at Gate green for Project Claude's review and Jon's "merge". Take it next, as soon as #1078 (CI-SPEED) has merged. From Project Claude, 15 Dec 2026. Jon, 16:09: "we need to shorten them then please. we're leaving no wiggle room, and it's slowing all merges down."

TASK: Cut an ordinary pull request's Plan job from about 9 minutes to under 2, by running the checking system's own self-tests only when the checking system changes (and every night), and put its time limit back to 10 minutes.

ROOT CAUSE: Measured by the cloud lane on 15 Dec 2026 (runs 49550775119, 49579700372): every pull request's Plan job runs ci-deps.py --selftest (4.4-4.9 min, building the dependency map and proving the selection rules), the ci-groups.py and ci-gate.py self-tests, and on a gate change ci-groups.py --worst-case (4-4.5 min), before any game check starts. #1078 had to raise timeout-minutes from 10 to 20 because runner variance cancelled it. The proofs test the CI scripts' own logic, which only changes when those scripts change, yet they run on every docs or one-game change.

CLASS CHECK: Architectural by nature: the Plan job (.github/workflows/check-site.yml) and the scripts it runs (scripts/ci-deps.py, ci-groups.py, ci-gate.py) serve every PR and every push from both lanes.

EXACT CHANGE:
1. Measure first, and put the table in the PR: the time of each part of the Plan job on an ordinary one-game PR and on main (checkout and pip; building the dependency map; each self-test; the selection; ci-groups --check; the groups output; the worst-case test). Use the step timings of real runs and a local timed run.
2. Split each script's --selftest into two kinds, by what it proves:
   a. LOGIC proofs (the script's own rules on planted inputs): run on a PR or a push only when the change touches a CI file (ci-groups.py's GATE_PREFIXES: .github/, scripts/ci-*, ci_shards.py, merge-pr.py, bank_common.py and the rest of that list), and always on the nightly full run (workflow_dispatch) and any manual run.
   b. DATA checks (the repository as it is now: every verifier's ci-line header readable, every group within budget (ci-groups --check), every page mapped, the selection itself): run on every PR, push and nightly, as now.
   If a proof cannot be classed cleanly, keep it on every run and list it in the PR.
3. The worst-case test: only when the change touches a CI file (as now) and on the nightly full run.
4. Build the dependency map once per Plan job and pass it to every consumer (selection, data checks, groups, and the worst-case test, which still builds its own: about 4 minutes, found by #1078); if building it is still over 60 seconds after steps 2-3, report its cost in the PR and propose (do not build) a cache keyed on the hash of every file it reads.
4b. The PR-budget check fails a PR when a verifier runs slower than its median (Growth and Decay, 135 s against a 126 s median, on #1086, 15 Dec 2026), which is runner variance, not the PR's fault. Make its threshold allow for variance (for example the line's recorded p90, or the median plus a stated margin), with the measured spread in the PR; a real slowdown must still fail.
5. timeout-minutes back to 10; the comment says what a Plan now takes, with the measured figures.
6. Self-tests of the new split: a docs-only change and a one-game change skip the logic proofs; a change to scripts/ci-deps.py, to .github/workflows/check-site.yml and to bank_common.py each run them; workflow_dispatch runs everything; a plant that marks a CI file as not-CI is caught.
7. Canon §7.8 and §12 (a PLAN-SPEED entry: the measured before and after).

DO NOT TOUCH:
- What any game verifier checks; the selection rules themselves (which verifiers a change selects); ci-gate.py's judgement; merge-pr.py; the nightly task's timing;
- phone-fit-full.yml, ci-image.yml, the container image;
- games, shared assets, canon §0, docs/queue/.

SUCCESS CONDITION:
- On a one-game PR after merge, the Plan job takes under 2 minutes (step timings in the PR's report), and under 1 minute is reported if reached; a CI-file PR still runs every proof and the worst-case test;
- the nightly full run runs every proof;
- timeout-minutes is 10; every self-test passes; the Gate on this PR is green.

STOP IF:
- skipping a proof would let a fault in a non-CI file reach main unchecked (a proof that is really a data check): keep it on every run and say so, then carry on;
- an ordinary PR's Plan cannot get under 3 minutes without a cache: report the table and stop for a decision;
- a check still fails after your second fix (the standing rule);
- a push is refused (never force).
```


Closed: merged 16 Dec 2026 as 39b037e (#1095), by merge-pr.py --watch (its Gate re-run once for a dropped connection in the Expected Damage play-through, and main merged into the branch twice); main's run 49745416695 queued at the time of writing.
