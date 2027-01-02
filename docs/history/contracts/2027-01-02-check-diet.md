# CHECK-DIET: the checks cost what they are worth

Lane: cloud (Gate files). Tier: Shared. Two PRs. Jon, 2 Jan 2027; Project Claude's entry in docs/queue/next.md.

## PR 1 contract

- **TASK:** check-large-screen.py, check-answer-lock.py and check-site.py tier 3 play the games a change touches, and check-large-screen.py's browser units shrink.
- **ROOT CAUSE:** the three play checks have no idea which game changed, so any selection of them plays the library; and the content groups are packed for the whole library, then filtered, so one game starts a job for most groups.
- **CLASS CHECK:** yes, three checks and the shared packer. One rule in ci-deps.py, one filter in ci_shards.py, one partial pack in ci-groups.py; no list in any check.
- **EXACT CHANGE:** ci-deps.py play_games() and narrow(); ci_shards.py selected_games()/keep(); ci-groups.py parts and groups for a partial selection; check-large-screen.py unit_names(); check-site.py tier 3 page filter; check-site.yml passes MAFFS_GAMES; the retired units' times leave ci-timings.json.
- **DO NOT TOUCH:** any maths, answer-key, marking, leaderboard, privacy, personal-details, publish-scope or content-safety check; `--static`; the nightly's coverage; any game or bank.
- **SUCCESS CONDITION:** planted changes to one game, one bank, one shared asset and the roster select what they should (self-tests); before and after figures for #1466's files and for everything; Gate green.
- **STOP IF:** a unit other than check-large-screen.py's sessions, extra sizes and engines would have to be retired (list it in decisions.md first).

## Close-out
Merged 2 Jan 2027 with `merge-pr.py --await-approval`: #1475 as d182417 (main run 53341428007, green), #1479 as b83b294 (main run in the watcher log).
