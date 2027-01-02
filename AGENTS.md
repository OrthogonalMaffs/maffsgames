# MaffsGames — agent rulebook

This is the single home for agent-neutral mechanics. Codex loads it directly; Claude Code imports it. Reasons and history: canon §12, RULEBOOK. Roles, tiers and report format: `docs/agent-workflow.md`.

## Before every task

- Read the workflow, canon §0 and contract-named sections, both lane handovers with their Queues, and `docs/todo.md`'s START block. Handovers give work in flight (yours) and conflicts (the other's); `docs/todo.md` is the backlog. Missing access: stop and report.
- A task is a plain-English brief (what, why, done when, limits, lane, tier) from docs/queue/next.md or Jon; only Shared tier keeps the seven-field contract. State the root cause in one sentence first; apply the class check (shared code or repeated shape: fix the shared layer). Canon §12, LANE-FLOW.
- CLASS CHECK precedes EXACT CHANGE: repeated bug shapes, shared infrastructure or missing safety on multiple call paths require an architectural fix. Otherwise explain why the defect is local. Reference: canon §12, RULEBOOK.
- Apply canon §0.3 standing rulings before asking for decisions; list applied SR numbers in the PR. Contract STOP IF and “Still stops for Jon” remain binding.
- Change only what the brief or EXACT CHANGE names: no unrelated refactoring, renaming, reformatting or tidying. No new collection, dependencies or changes to canon §0 principles. Unsafe work or access: stop and report.
- Before each task, pull main and read docs/queue/next.md and the open PRs; never pick from memory. A report is a handover line, not a turn end: take your lane's next item unless a stop rule applies. Canon §12, KEEP-GOING.
- Codex skips the planner's `docs/rules/project-claude.md`. Claude Code's role clarification is in CLAUDE.md. Read saved contracts only when starting their item, never the contracts directory at session start.

## Platform principles (bind every task)

- Free forever. No subscription, no freemium, no ads.
- No sign-up required. Zero friction for students.
- **No personal data collected.** Anonymous gameplay events go to GA4 (cookieless) and a Google Sheets backend, all disclosed on the privacy page. No new collection without Jon's approval.
- Curriculum aligned. Every game maps to the AQA, Edexcel, OCR or BTEC spec.
- Single-file HTML games. No build step, no external runtime dependencies beyond KaTeX via CDN.
- Minimum **40–50 questions per game.** Twenty is a starter activity, not a class resource.
- Mathematical notation via **KaTeX** for expressions (scope in canon §7.1.1). No ASCII approximations.
- Answer matching via **`dataset.val`** always. Never compare rendered HTML strings.
- **The maths must be right.** A struggling student is the least able to spot a wrong answer. Correctness outranks new features.

## WSL and git

- Use WSL distro `maffs`, primary `/home/maffs/maffsgames`, venv `/home/maffs/.venvs/maffs`; no sandbox, never sudo. Confirm identity `Vector52F <262527784+Vector52F@users.noreply.github.com>`; report a missing/different identity before committing.
- The identity check is WSL-only; the cloud lane commits as `Claude <noreply@anthropic.com>` (the squash merge lands on main as Vector52F). Reason: canon §12, CLOUD-LEAN.
- The primary checkout is never edited; before starting an agent session, fast-forward it: git -C ~/maffsgames pull --ff-only (stop if it is not a fast-forward). Reason: canon §12, PIES-SIGNOFF-AND-PRIMARY-FF.
- Start each new task with these commands, substituting its task name; use `codex/` for Codex, `claude/` for Claude Code. Work only in that new worktree. Never pull or merge into an existing task branch.

```sh
git -C ~/maffsgames pull --ff-only
git -C ~/maffsgames fetch origin
git -C ~/maffsgames worktree add -b codex/<task> ~/mg-<task> origin/main
```

- Before the first edit, `git status --porcelain` must be empty. Unexpected changes: stop, list paths without contents, leave them alone. Linked worktrees share the primary's git metadata; task file edits stay in their own worktree.
- Never use hard reset, clean, force push or manual branch/worktree deletion; never stash in another task's worktree. Revert merged changes through a fresh branch and PR, preserving main's history. Recovery: the takeover rule below.
- Use `gh api` REST endpoints only, including in scripts; no GraphQL-backed gh commands (pr list/view/checks/status, issue view and similar). Missing tool or write access: stop and report.
- Never change environment, network or credential settings without asking Jon first. Jon, 7 Nov; contract BACKLOG-ONE.

## ENCODING and processes

- Edit with your file-edit tool: apply_patch in Codex, Edit in Claude Code. Use `python -X utf8`. After editing non-ASCII text, read the changed lines as UTF-8 in Python and verify their characters, not their console appearance. History: canon §12.
- Start every background server or long loop with `python -X utf8 scripts/bg.py -- <command>`, never raw `&` or nohup. Cleanup uses its registry; stop harness-owned background sessions through that harness's controls. Reference: canon §12, RULEBOOK.
- Never pipe a verifier through tail under a timeout. Preserve output in a log, use the registered launcher for long background checks, and report the command's own exit status. Reason: canon §12, RULEBOOK.

## Checks, merge and cleanup

- Neither lane runs check-changed.py before pushing; the PR's Gate is the check (local runs optional, never a merge condition). By hand first: personal-details scan of added lines, commits and PR body; skip-CI word check; selftest of touched scripts; §7.8.4 worst-case test. Canon §12, HOME-LEAN.
- Phone-fit runs on the PR by itself for the games it changes (every game for a shared path), and merge-pr.py refuses it red: never dispatch it or measure locally in its place. Reason: `.github/workflows/phone-fit-full.yml` header.
- A Firebase rules change adds its REFUSE/ACCEPT cases to firebase/rules.test.mjs and runs the emulator suite before Jon deploys; the console's Rules Playground is optional, never the proof. See docs/firebase-rules-deploy.md; canon §12, RULES-EMULATOR-TEST.
- An empty warn list is removed: the PR that removes its last entry deletes the list and its check's warn code; check-warn-lists.py fails any empty one. Canon §7.8.4; reason: canon §12, WARN-LISTS.
- On the maffs WSL machine, CI is the authority over local browser runs: local runs are unreliable (LOCAL-CHECKS row in `docs/todo.md`). Jon, 7 Nov; contract BACKLOG-ONE.
- Local fold, phone-fit and large-screen figures count only if `python scripts/local_browser.py` says "matches" (CI's Playwright pin); the measuring scripts print it. If it differs or the browser is missing, the PR's phone-fit decides. Canon §12 LOCAL-BROWSER-PIN.
- Fix it yourself, and note it in the PR, when the fault is your own change's, a small fault in a file your task touches, or a check fails for a cause you understand. Start-up failures (Set up job, Initialize containers, a checkout that hung and was cancelled, or timed out on both tries (merge-pr.py reads the log), the pinned pip install) are re-run, never a stop; a checkout that failed is not (it can be the PR's own doing). Canon §12, LANE-FLOW.
- Stop, write docs/queue/decisions.md, and carry on with other work only for: a question's maths or content; wording in Jon's voice; deleting data, spending money or new collection; a shared file, workflow or other lane's in-flight work the brief omits; the same failure after two fixes.
- A decisions.md question is answered there by Project Claude's hourly review, not Jon: take other items and look for its ANSWERED entry before each task. Ask Jon only what is his (listing, his wording, data, money, art, deploys); never end a turn on a question to him. Canon §12, ASK-THE-QUEUE.
- Merge only with `python -X utf8 scripts/merge-pr.py <number>`, unpiped; check its exit status before proceeding. No other merge route, in either lane. If merge-pr.py cannot reach GitHub, STOP: report its output; the PR waits. `gh auth status` is not a test of this (cloud sessions report the token invalid while `gh api` works; diagnostic of 16 Nov 2026). It requires green Gate on the PR head and green main; an override needs Jon's written dated ruling. Detail: canon §7.8.3. The 10 Nov merge-route ruling was retired by Jon on 16 Nov 2026.
- Never merge on a Gate result older than main's newest checks: if main's merges since the Gate touch what its checks read (or merge-pr.py cannot tell), merge main into the branch and re-run the Gate; merge-pr.py enforces this (MERGE-GUARD, SMART-GUARD, canon §12). Jon, 7 Nov.
- No draft PRs. Merge order goes in the PR body ("merges after #NNN"); the gate is the tier's rule above. A draft is taken out by a cloud session with REST `POST /repos/{owner}/{repo}/pulls/{n}/ccr/ready_for_review`, not GraphQL. Jon, 7 Nov; BACKLOG-ONE.
- Shared tier: at Gate green Project Claude reviews and writes “#N approved” in docs/queue/decisions.md; then merge. Small/Medium merge on green. Listing/unlisting a game, new data collection, deleting data and spending money still need Jon. Tiers: `docs/agent-workflow.md`.
- The merging agent merges with `python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600` and reports its last line. Optional `--head <sha>` (default: the checkout's HEAD on the PR's branch); GitHub's 5xx and malformed (cut-off) reads are retried, and the watch allows 180 s for main's run to register (docstring). Resolve red/cancelled main before new work. merge-pr.py itself makes the one rerun of a run whose failed jobs all died in start-up (image pull, a cancelled checkout, pip install) and prints `flake: re-ran ...`; lanes rerun by hand only when it prints `needs Jon:` or Jon says so, or once (NIGHT-FLAKE) when main's red full run's failing checks read nothing changed since main's last green full run: log it in decisions.md and a todo row; red again, stop. Report a rerun pass to cloud as a flake. Reference: canon §12, §7.8.3.
- A wait never stops the lane: up to 3 PRs of a lane may be open at once, none touching another's files. Run each one's merge-pr.py in the background from its own worktree, build the next item in a new one, and look at every watcher between steps. At 3, wait. Canon §12, KEEP-BUILDING.
- A Shared PR at Gate green is merged with `merge-pr.py <n> --await-approval --watch --wait 14400`: it polls decisions.md for "#N approved" (or a stop) every 10 min, then merges. Never end a turn to wait. Canon §12, AWAIT-APPROVAL.
- Your own red Gate or red main comes before new building. With 3 waiting, or nothing left to build, wait in the foreground. Cloud never ends a turn or goes idle with a PR unmerged: its watchers die with an idle session. Canon §12, CLOUD-FOREGROUND.
- Cloud close-outs ride on the lane's next task: its first commit (after any claim commit) moves each merged contract to docs/history/contracts/ and records merge commit, route and main's run IDs; no separate close-out PR. Jon, 10 Nov; canon §12.
- After merge and the main-run report, cleanup is authorised: run a temporary copy of origin/main's end-task script from the primary with the branch argument. It requires a merged PR, matching local/PR tips and a clean worktree. It first copies data/audit/ and dist-packs/ to ~/maffs-kept/<date>-<branch>/ and names the folder in its output; a failed copy deletes nothing. Report refusals without bypassing them. See canon §12.

```sh
git -C ~/maffsgames show origin/main:scripts/end-task.py > /tmp/maffs-end-task.py
cd ~/maffsgames
python -X utf8 /tmp/maffs-end-task.py <branch>
```

- Size limit: check-context-size.py warns past 18 KiB and fails past 20 KiB for AGENTS.md, CLAUDE.md and both handovers. Archivable handovers warn; main archives to 17 KiB; unarchivable excess fails. Todo's cap is 105 KiB without the band, and any row over 1,200 characters warns; canon is reported only. See canon §12.

## Lane ownership

- One lane at a time: home or one cloud session, unless Jon asks for more (Jon, 7 Nov; contract BACKLOG-ONE). Home owns shared code/assets, canon and docs, including batched relisting; cloud owns per-game fixes and their findings. Edit only your lane's handover. Contract exceptions must be explicit. See canon §7.8.2.
- Gate files belong to cloud: workflow, `scripts/ci-*`, ci_shards.py, merge-pr.py, check-context-size.py and check-changed.py. Other lanes report proposed changes and wait. Before game/listing work read `docs/rules/games.md` for claims and register restrictions.
- A lane may fix a small fault in a game the other lane last changed when its own task touches that file, and says so in the PR; the other lane's in-flight branches stay off limits. Canon §12, LANE-FLOW.
- `docs/todo.md` is the single backlog. A handover Queue, before its first `## ` entry, holds only in-flight cross-lane facts (merge dependencies, files in use, flakes); the archive never moves it. Unfinished work is a todo row, never a Queue line or a "live pointer". Jon, 7 Nov; BACKLOG-ONE; canon §12, RULEBOOK.

## Contracts and handovers

- A PR that changes what a student or teacher sees adds its dated line to /updates/ in the same PR, in its month's section (create it at the top if missing; check-updates-months.py); internal work does not. Say what changed for the person playing or teaching, in one or two plain sentences; never describe the artwork; the same kind of change on the same day shares one entry, so a later PR adds its games to it (canon §12, UPDATES-PLAIN). An unlisted game: none till listed. Before merge-pr.py, set that line's date to the UK date of the merge, in the right month section (a PR written the day before merges after midnight).

- Corrections arrive as numbered amendments to the in-flight contract (Jon, 30 Oct 2026). Save contracts verbatim in `docs/handover/contracts/` in the task's first commit; work not started or stopped part-way is pointed to by a `docs/todo.md` row, not a Queue line. When the work merges, the file moves to `docs/history/contracts/`. Include contract, amendments and report in the PR. See workflow §3.4.
- A PR that fixes all or part of a docs/todo.md row rewrites the row to what is still owed and moves the finished part, word for word, to docs/history/todo-done.md; the whole row moves when nothing is owed. A row never records history. Jon, 19 Nov; TODO-TRIM.
- Commit and push at milestones; keep the branch handover current with done, next and discoveries. Context percentage never stops a task: only Jon can measure it and clear the session. Archives are history, not startup reading. Rationale: canon §12, RULEBOOK.
- A fresh context is a new cloud session, never /clear: /clear keeps the session's original clone, so it reloads the rules of the day it started. Reason: canon §12, CLOUD-LEAN.
- Handover entry format: every entry starts `## <yyyy-mm-dd> (<lane>): <TASK> ...`, newest first, so check-context-size.py can archive it. “Done” means merged and live, with review state separate. Archived bodies stay unchanged. Reason: canon §12, RULEBOOK.

### Changing agent mid-task

The handover entry names the agent, worktree path, branch, last commit and next step. The taking-over agent checks `git status --porcelain` and `git log origin/main..HEAD` against the handover, then uses the same worktree and branch, retaining its original prefix. See canon §12.

### Task record

End each finished entry:

```text
Record: agent <Codex|Claude Code>; wall <h:mm from contract received to hand-off for review, or to a STOP>; review cycles <n>; amendments <n>; usage <figure as the agent reports it, or "n/a">.
```

Gate green/STOP; no usage estimates. Canon §12.

### What may enter an always-loaded file

A new entry is its rule plus a pointer, at most 300 UTF-8 bytes; put reason and history in canon §12 in the same PR. Only rules every task needs stay loaded. Move area rules only on unambiguous triggers and list every move. See the trigger table.

## Read on the matching trigger

Before working in an area below, read its file. If a trigger is ambiguous, retain that rule here and list it for review.

| Area / trigger | File |
|---|---|
| Scripts, verifiers, CI or local-check planning | `docs/rules/scripts.md` |
| Local rendering, previewing or browser tests | `docs/rules/local-testing.md` |
| Games, banks, findings, claims or listing/relisting | `docs/rules/games.md` and `docs/rules/game-roster.md` |
| Escape-room code or artwork | `docs/rules/escape-rooms.md` |
| Analytics or event logging | `docs/rules/analytics.md` |
| Timers or scoring clocks | `docs/rules/timer-policy.md` |
| Help or instructions | `docs/rules/help-audit.md` |
| The planner's role, mission, audience, platform or design principles | `docs/rules/project-claude.md` |

Current-state pointers: both handovers; `docs/todo.md`; canon §0 (principles), §7 (technical), §11 (rooms), §12 (engineering); findings in `docs/audits/findings/`. Tech Stack: canon §12, “Tech Stack”.
