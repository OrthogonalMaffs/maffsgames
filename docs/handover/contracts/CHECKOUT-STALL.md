## CHECKOUT-STALL: a job that hung on its checkout is re-run like any other start-up failure (lane: cloud; tier: Shared, a Gate file; small)

What: Project Claude, 27 Dec 2026. #1297's Gate went red at 18:41 only because the Plan job's "Run actions/checkout@v4" hung for 10 minutes and was cancelled at the job limit (run 52152755336). merge-pr.py's one automatic re-run covers STARTUP_STEPS ("Set up job", "Initialize containers", the pip install) and not the checkout, so the PR sat red for an hour until Project Claude re-ran the job. Nothing of the PR had run.
Do: add the checkout step, by the name GitHub gives it, to STARTUP_STEPS and the docstring. A failure in any later step stays red. Self-test: a job cancelled in checkout is re-run once; the same twice is red; a job that passed checkout and failed a check is red.
Done when: --selftest passes, Gate green, Project Claude's approval, merged.
Stop if: a checkout failure can come from the PR's own change (a bad ref, a conflict) and would be hidden: re-run only a cancelled or timed-out checkout then.
