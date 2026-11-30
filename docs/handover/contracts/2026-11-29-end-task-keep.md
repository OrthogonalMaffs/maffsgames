END-TASK-KEEP (Project Claude, Sun 29 Nov 2026 18:05; checked against main 0ba121d). Home lane. Tier: Shared (scripts/end-task.py is a lane tool whose --selftest CI runs): stop at Gate green for Project Claude's review and wait for Jon's "merge".
Send: now (the home lane is free: ANSWER-AUDIT-RUN merged as 4732e35).
Recommended: Claude Code, Sonnet, effort medium. One function and its self-test in one script, plus two lines of docs.
Jon, 29 Nov 2026 17:44 and 17:50: yes to a fix so tool output survives a worktree's removal, made in end-task, the one place a worktree is deleted.

TASK: Make scripts/end-task.py copy a worktree's costly ignored outputs (data/audit/ and dist-packs/) to a folder outside the worktree before it removes the worktree, report where they went, and delete nothing if the copy fails.

ROOT CAUSE: Shown: end-task.py removes the worktree with `git worktree remove` (scripts/end-task.py:226). Git deletes ignored files with the worktree, and its "clean worktree" check (`git status --porcelain`, docstring line 3 of the conditions) does not see ignored files. .gitignore ignores data/audit/ (the answer audit's raw requests and results from paid API batches) and dist-packs/ (the printable packs built by tools/pack-generator/build_pack.py). On 29 Nov 2026 ANSWER-AUDIT-RUN's end-task deleted data/audit/<run>/, the raw results of a $1.59 run, which the committed report (docs/audits/answer-audit-2026-11-29.md) still points at.

CLASS CHECK: A class: every tool that writes a costly output to an ignored folder inside a worktree loses it the same way (two today: scripts/audit-answers.py and tools/pack-generator/build_pack.py). The fix goes at the one shared layer every lane passes through, end-task.py, with one list of what it keeps, so no tool has to remember. data/banks/ is ignored too but stays off the list: scripts/extract-banks.py rebuilds it free in about 90 s.

EXACT CHANGE:
1. First commit: the standing close-out of ANSWER-AUDIT-RUN (#951) in your new entry in docs/handover/home.md: merged as 4732e35; merge-pr.py's last line "main 4732e35 run 46288309063: GREEN"; main's check-site, phone-fit-full and pages run IDs on 4732e35, each confirmed from GitHub Actions. git mv docs/handover/contracts/2026-11-29-answer-audit-run.md docs/history/contracts/. In the same commit, save this contract verbatim as docs/handover/contracts/2026-11-29-end-task-keep.md.

2. scripts/end-task.py:
   a. A module constant KEEP = ("data/audit/", "dist-packs/"), with a comment: ignored outputs that cost money or time to remake; data/banks/ is left out because extract-banks.py rebuilds it free. A function keep_outputs(wt, branch, keep_root) that:
      - lists the worktree's ignored paths under each KEEP entry (git -C <wt> ls-files --others --ignored --exclude-standard, filtered by prefix);
      - copies each, keeping its path under the worktree, to <keep_root>/<YYYY-MM-DD>-<branch with "/" as "-">/ (keep_root defaults to ~/maffs-kept; a folder of that name that already exists gets "-2", "-3" and so on);
      - checks every copied file's size against its source;
      - returns the folder and the file count, or raises with the reason.
   b. end_task(): after plan() passes and the registered processes are stopped, and before the first removal step, call keep_outputs() when there is a worktree. If it raises, print "REFUSED: could not keep <path>: <reason>\nNothing was deleted." and return 1. If it kept files, print "kept <n> file(s) in <folder>" for each KEEP entry it found. Nothing found: print nothing extra.
   c. The docstring: one paragraph saying what it keeps, where, why (the 29 Nov loss), and that a failed copy deletes nothing.
   d. --selftest, beside the existing cases, with keep_root a temporary folder:
      - a merged branch whose worktree holds ignored data/audit/run/results.jsonl and dist-packs/p.pdf: both are found byte-identical under the kept folder after the removal, and the output names the folder;
      - the same with keep_root unwritable (a file where the folder should be): REFUSED, the worktree and branch still exist;
      - an ignored data/banks/x.json: not kept;
      - a worktree with no KEEP outputs: removed as before, nothing printed about keeping.
      Add data/audit/, dist-packs/ and data/banks/ to the self-test repo's .gitignore.
   e. The ci-line comment on line 2 gains "; costly ignored outputs kept before removal".

3. AGENTS.md: the end-task bullet (it begins "- After merge and the main-run report, cleanup is authorised") gains one sentence: "It first copies data/audit/ and dist-packs/ to ~/maffs-kept/<date>-<branch>/ and names the folder in its output; a failed copy deletes nothing." Keep the entry within AGENTS.md's size rules.

4. docs/canon.md, under "## 4. End of task": after the paragraph that begins "`end-task.py` refuses (and deletes nothing)", the same sentence.

5. Open the PR; stop at Gate green for Project Claude's review (Shared tier). After Jon's "merge": python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600 from the primary checkout; record its last line and main's run IDs in home.md. When you run end-task for this branch, use the new copy from origin/main as AGENTS.md says, and report its "kept" lines (there should be none).

DO NOT TOUCH: scripts/audit-answers.py, scripts/extract-banks.py and tools/pack-generator/ (they keep writing where they write now); .gitignore of the repo; scripts/bg.py and the process-stopping code in end-task.py; plan()'s three conditions; every game, bank and shared asset; docs/todo.md; docs/handover/cloud.md; games/venn-diagrams-again/ and schools/assets/hcf-lcm-gen.js (the cloud lane's VENN-DIAGRAMS-AGAIN-BUILD is working there). Never use --force anywhere.

SUCCESS CONDITION: end-task.py keeps data/audit/ and dist-packs/ outside the worktree before removing it and says where; a failed copy refuses and deletes nothing; data/banks/ is not kept; --selftest passes with the four new cases; AGENTS.md and canon's End of task section say so in one sentence each; the #951 close-out is in the first commit; Gate green; merged by merge-pr.py after Jon's "merge"; main green.

STOP IF: (1) `git ls-files --others --ignored --exclude-standard` does not list the planted ignored files in the self-test repo on Windows or in WSL (report the output; do not switch to walking the folder by hand without saying so). (2) Keeping needs a change to plan() or to the removal steps beyond inserting the call. (3) The AGENTS.md sentence would break an AGENTS.md size or entry rule: report the figures. (4) A check still fails after your second fix (standing rule). (5) main is red when you come to merge: report it; never --override. (6) merge-pr.py can't reach GitHub, or a push is refused (never force). (7) Anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies: report it under "Decided for you", and never use it to override a STOP IF.
