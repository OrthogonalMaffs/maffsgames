# GROUPS-SELFTEST (cloud, 2 Jan 2027; Shared: a Gate file)

TASK: Stop a recorded time turning every PR's Plan job red.

ROOT CAUSE: `ci-groups.py --selftest` asserted that the repo's pack had no time findings. PROCESS-JAN 4 made those warnings everywhere except this line. Main's timings commit 82e610d03 recorded Tax Theft at 354 s (budget 270 s), and every Plan job failed from then.

CLASS CHECK: Yes: shared Gate code that every PR in both lanes runs. The fix is in that code.

EXACT CHANGE: `scripts/ci-groups.py`, `selftest()`: the assertion checks `cap_faults(groups())`, what `--check` fails on.

DO NOT TOUCH: budgets, timings, the pack, any other assertion, any check's behaviour.

SUCCESS CONDITION: `ci-groups.py --selftest` passes on main's present timings; the PR's Plan is green.

STOP IF: the self-test fails for a second reason.

## Close-out
Merged 2 Jan 2027 as 5dd1b2e (#1480, "#1480 approved" 20:30) with `merge-pr.py --await-approval`.
