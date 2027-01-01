# docs/queue: how work and questions reach the lanes

LANE-FLOW trial, started 14 Dec 2026 (Jon). Reasons: canon §12, LANE-FLOW.

- `next.md` is the ordered work list. `decisions.md` holds open questions.
- Project Claude and both lanes may commit to `docs/queue/` directly on main. Put `[skip ci]` in the message and touch no other path in that commit.
- Briefs are plain English: what to do, why, done when, limits, lane, tier. The seven-field contract is for Shared-tier tasks only.
- At the start of every task read `decisions.md` in full (it is kept short), and only part of `next.md`: list its titles with `grep '^## ' docs/queue/next.md`, then read your own item and any MERGE HOLD. Never open the `decisions-20*.md` archives for a task.
- Whoever writes to `decisions.md` also deletes the entries that are answered and acted on, in the same commit. Git keeps them.
- A merge conflict in a docs file (docs/todo.md, canon, a handover, this folder): combine the two edits yourself, keeping both lanes' changes. Write decisions.md only if they contradict each other.
- Never stop while next.md has work for you. When you are waiting (a Gate, main's run, another PR, a hold), check again every 5 minutes and carry on the moment it clears; a hold means "pause merging", not "end your turn". When your list and the "either" items are empty, check next.md every 15 minutes for new items. An idle session needs Jon to wake it, which is what this trial exists to stop.
- Keeping going (Jon's review of 16 Dec 2026: every stall that day was one of these):
  - A reply with no tool call ends your turn, and an ended turn waits for Jon. So while next.md has work for you, never reply: put progress in the PR, your handover or decisions.md, and make your next tool call. Reply only when your list and the "either" items are empty (after writing "<lane> list empty" in decisions.md) or at a STOP.
  - A waiting PR does not stop you (Jon, 27 Dec 2026; canon §12, KEEP-BUILDING): up to 3 of your PRs may be open. Run each merge-pr.py in the background from that PR's own worktree, build the next item, and check the watchers between steps.
  - Cloud: a background process is stopped a few minutes after your turn ends, so never "start it in the background, then reply". At 3 waiting, or with nothing left to build, wait in the foreground.
  - Home: a monitor or watch that expires before the thing it waits for ends your wait silently. Use merge-pr.py --watch --wait 3600, or re-arm a monitor before it expires.
  - Never run a game's full verifier set or the play-throughs locally: the PR's Gate is the check (AGENTS.md, HOME-LEAN), and local runs have run Jon's PC out of memory. Run only the selftests of scripts you touched, then push.
  - Before you call an item done or close it out, check its "Done when" against current main and quote the evidence (a count, a file:line, a run ID). A commit message or your own memory is not evidence.
- Before every merge-pr.py run, read origin/main's docs/queue/next.md: if it has a MERGE HOLD section that does not name your PR, do not merge; keep building and check again every 5 minutes. Project Claude sets a hold when a Shared PR has been approved and keeps losing the race.
- Shared tier (Jon, 15 Dec 2026, 16:47; confirmed 16:48): at Gate green, write "Shared PR #N ready for review" in decisions.md and carry on with other work. Project Claude reviews and writes "#N approved" (or what to change) there; on "approved" the lane merges with merge-pr.py. Jon's "merge" is no longer needed. Still for Jon: listing or unlisting a game, new data collection, deleting data, spending money.
