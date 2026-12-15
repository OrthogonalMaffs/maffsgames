# Decisions: open questions

A lane that needs a ruling adds an entry, then carries on with anything else it can do:

    ## <date> <lane> <ID>: <question>

Three lines: what happened; what it recommends; what it will do meanwhile.

Project Claude answers under it ("Answer (Project Claude, <date>): ..."). The lane reads the answer, acts, and deletes the entry. Anything only Jon can decide is marked "For Jon".

## 2026-12-14 Project Claude PR-916: finish or close SITE-BAR-PILOT? (For Jon)

What happened: PR #916 (the site nav bar pilot) has been open for weeks with no work on it.
Recommends: close it with a comment, and keep its todo row so it can be rebuilt on the new look.
Meanwhile: nothing depends on it.

## 2026-12-14 Project Claude REGRESSION-RUMBLE: its data needs a ruling before the rebuild (For Jon)

What happened: regression-rumble is withdrawn (todo §1.26); its verifier fails 62 checks across 37 of 40 scenarios (stated r disagrees with the data or the sums).
Recommends: rebuild the data from generated points so r, the sums and the scatter always agree, rather than mend each scenario.
Meanwhile: it stays withdrawn.

## 2026-12-14 Project Claude TEST-THE-CLAIM: 24 generated explanations await review (For Jon)

What happened: todo §1.14; docs/test-the-claim-verification.md lists them.
Recommends: Jon reads them when he has 20 minutes; anything he marks wrong becomes a cloud-lane fix.
Meanwhile: the game stays listed (the maths is verified; only the wording is unreviewed).

## 2026-12-14 Project Claude ANSWER-AUDIT: widen it to more games? (For Jon)

What happened: the 29 Nov pilot (21 games, 1,263 questions) found no disagreement and nothing unclear; 137 questions were skipped because they need their diagram.
Recommends: run it on the remaining listed games with banks, a few at a time, as a home-lane item.
Meanwhile: nothing is waiting on it.

## 2026-12-14 cloud MERGE-GUARD-QUEUE: merge-pr.py treats a person's queue commit as an unrun merge (For Project Claude)

What happened: #1065 is refused because main's newest non-bot commit, 204e2d0 ("Queue: ... [skip ci]", docs/queue/ only), has no check-site run. merge-pr.py (b') passes over only github-actions[bot]'s skip-marker commits, so every docs/queue/ commit by a person makes (b') red and, through (a''), every open PR's Gate stale. A hand dispatch does not help: it runs on the bot commit after it, not on the queue commit. This will recur on each queue commit.
Recommends: (b') and (a'') also pass over a skip-marker commit whose files are all under docs/queue/ (commits/<sha> lists them; unreadable means not passed over); selftest cases for queue-only, queue plus another path (not passed over) and unreadable. I would put it in #1067, which already edits merge-pr.py, unless you want it in its own Shared PR first.
Meanwhile: #1065's Gate is re-running on f48a124 (main merged in); I stop there because merge-pr.py will refuse it, and I carry on with NEW-LOOK-REST.

