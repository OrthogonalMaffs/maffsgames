# MERGE-GUARD-NIGHT (docs/queue/next.md at f580568, verbatim)

## MERGE-GUARD-NIGHT: a nightly red that a newer green full run has cleared stops blocking merges (lane: cloud; tier: Shared, a Gate file)

What: Project Claude, 27 Dec 2026. scripts/merge-pr.py holds two rules that disagree. check_nightly() says a newer green full run clears a red one. check_main() judges main's newest merge by its newest push-or-manual run, so a red manual nightly on that commit replaces the commit's own green push run, and a later green full run cannot clear it when only skip-marker commits followed. That blocked every PR on 27 Dec (28abe42: push run 51695772113 green, nightly 51704377453 red, newer full run 52077032220 green).
Class check: the fault is in the shared guard, so fix it there; no override and no routine of unblocking commits.
Do: check_main() judges the newest merge by its push run, and by a manual run only when the commit has no push run. A red full run, manual or scheduled, stays check_nightly()'s to judge. Update the docstring's (b), (b') and (b'') and canon 7.8.3 to match.
Self-test cases: push green, nightly on the same commit red, newer full run green: passes. The same with no newer full run: refused, by check_nightly(). Push run red: refused. No push run and a red manual run: refused. No push run and a green manual run: passes.
Done when: --selftest passes, Gate green, Project Claude's approval, merged.
Stop if: any case that is refused today for a real failure would pass.

