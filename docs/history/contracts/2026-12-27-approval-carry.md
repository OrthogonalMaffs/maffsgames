## APPROVAL-CARRY: an approval carries over when the only change since is a merge of main (lane: cloud; tier: Shared, a Gate file)

What: Project Claude, 27 Dec 2026. merge-pr.py's approval_verdict() accepts "approved at <sha>" only for that exact head. When main moves and the lane merges it in, the approval stops counting although nothing in the PR changed, and the PR waits for another review. It happened twice on 27 Dec: #1287 (24565af3 to 4d024574) and #1291 (0e91ce10 to 4eccbc54).
Class check: every Shared PR that falls behind main meets this, so the fix is in the shared guard, not in the wording of each approval.
Do: when the approved sha is not the head, the approval still counts if all of these hold: the approved sha is an ancestor of the head; every commit added since on the PR's side is a merge of main; and every file the PR changes, outside docs/handover/ and docs/queue/, has the same bytes at the approved sha and at the head. Anything else, or anything that cannot be read, needs a fresh ruling as now. A newer "stop" still wins. The green Gate, phone-fit and freshness rules do not change. Update the docstring and canon's AWAIT-APPROVAL.
Self-test cases: a merge of main only (counts); one more commit of the lane's own (does not); a merge that changes one of the PR's files (does not); a rebased or unrelated head (does not); a stop written after the approval (stops); an unreadable comparison (does not).
Done when: --selftest passes, Gate green, Project Claude's approval, merged.
Stop if: any code nobody has reviewed could merge under an old approval.
