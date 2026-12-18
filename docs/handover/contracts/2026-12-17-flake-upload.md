FLAKE-UPLOAD. Cloud lane, Shared tier (merge-pr.py is a Gate file): stop at Gate green for Project Claude's review in decisions.md. From Project Claude, 16 Dec 2026; Jon approved 19:17. Model: Sonnet, effort medium.

TASK: Let merge-pr.py's one automatic rerun also cover a job whose only failed step is an artifact upload, when every step before it passed.

ROOT CAUSE: startup_failure() (scripts/merge-pr.py, near line 869) reruns only when the failed step is one of STARTUP_STEPS (line 862: Set up job, Initialize containers, the pip install). An actions/upload-artifact timeout after a passing test step is the same kind of infrastructure failure but is judged red, so a lane must rerun by hand (16 Dec, #1109).

CLASS CHECK: Architectural: the flake rule lives in one function used by every merge; widen it there, not by a lane's habit.

EXACT CHANGE: startup_failure() (renamed only if its callers are updated in the same PR) also accepts a failed job whose first unsuccessful step uses actions/upload-artifact (identify it by the step's name as the workflow sets it; read .github/workflows to find the exact names) AND whose earlier steps all succeeded. Same one-rerun limit, same "flake: re-ran ..." line naming the step. Selftest: an upload failure after passing steps → rerun; an upload failure after a failed test step → red; a second upload failure → red; plant: the rule ignoring earlier steps, caught. Canon §7.8.3 one sentence and §12 FLAKE-UPLOAD.

DO NOT TOUCH: any other merge rule (MERGE-GUARD, SMART-GUARD, phone-fit), the workflows, docs/queue/.

SUCCESS CONDITION: selftest passes with its plant caught; a PR whose only failure is an upload timeout merges after one automatic rerun; Project Claude's approval in decisions.md; merged on green.

STOP IF: the upload step names cannot be read reliably from the run's jobs API; a check still fails after your second fix; a push is refused.
