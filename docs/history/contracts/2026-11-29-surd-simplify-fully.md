SURD-SIMPLIFY-FULLY (Project Claude, Sun 29 Nov 2026 20:50; re-checked against main 07da94b, Mon 30 Nov 21:55). Home lane. Tier: Medium (one game's bank, its verifier, re-keyed entries in scripts/checker-allowlist.json and one canon sentence): merge on green with merge-pr.py.
Send: now (the home lane is free: END-TASK-KEEP, #952, merged as f425be9).
Recommended: Claude Code, Sonnet, effort medium. A wording change on 69 questions, one verifier rule with a plant, and a mechanical re-key.
Jon, 29 Nov 2026 17:44, 17:50 and 20:28: "Simplify fully" for the surd questions; the rule fixed, not only the instances ("fully should be the aim"): every question in the game with these four asks says "fully".

TASK: In Surd Simplifier, make every ask that means "simplest form" say so ("Simplify fully", "Rationalise and simplify fully", "Expand and simplify fully", "Simplify fully, rationalising the denominator"), make the game's verifier fail any question with a wrong option equal in value to the key unless its ask names the form, and record in SR-4 that plain "Simplify" does not name it.

ROOT CAUSE: Shown: the answer audit (docs/audits/answer-audit-2026-11-29.md; 10 items RESOLVED, listed in PR #951's body) had 6 surd-simplifier items where the first model chose an option equal in value to the key but not simplified (e.g. \sqrt{16} beside 4). Shown (Project Claude, bank_common.parse_value/equal on data/banks/surd-simplifier.json): 27 questions offer a wrong option equal in value to the key under an ask that does not say "fully" or "simplest form": GCSE 8 "Simplify", 4 "Rationalise and simplify", 1 "Simplify, rationalising the denominator"; A-Level 7 "Simplify", 5 "Rationalise and simplify", 2 "Expand and simplify". SR-4 (canon line 67) allows an equal-value option only "unless the ask names the form that tells them apart"; scripts/verify-surd-simplifier.py:15-18 treats every ask as naming simplest form, so plain "Simplify" passes. Jon ruled that it does not.

CLASS CHECK: Checked for a class. Across every bank (data/banks/, 117 games), equal-value options appear only where the ask names the form (standard-form-blitz, decimal-detective, index-laws: their checker-allowlist.json B11 reasons quote "in standard form", "to 2 decimal places", "as a single power of 5") and in surd-simplifier, the only game whose B11 reasons quote an ask that names no form (plain "Simplify" and its three siblings: 43 entries). So the fault is local to this game's asks and its verifier's assumption, and is fixed there; SR-4's new sentence keeps the rule for every future game.

EXACT CHANGE:
1. First commit: your lane's standing close-out of END-TASK-KEEP (#952: merged as f425be9; merge-pr.py's last line, main's check-site, phone-fit-full and pages run IDs, each confirmed from GitHub Actions; its end-task "kept" lines), with its contract moved to docs/history/contracts/. In the same commit, save this contract verbatim as docs/handover/contracts/2026-11-29-surd-simplify-fully.md.

2. games/surd-simplifier/index.html, the QUESTIONS object (both levels), the ask field only, every item with exactly these asks (counts on main 07da94b):
     'Simplify'                                 (33) -> 'Simplify fully'
     'Rationalise and simplify'                 (23) -> 'Rationalise and simplify fully'
     'Expand and simplify'                      (12) -> 'Expand and simplify fully'
     'Simplify, rationalising the denominator'   (1) -> 'Simplify fully, rationalising the denominator'
   69 asks in all. No q, correct, d or WORKING field changes, and no other ask changes ('Convert to a fraction in its simplest form', 'Write in its simplest form', 'Rationalise fully', 'Simplify fully' and 'Rationalise, giving your answer in the form a + b√3' already name the form).

3. scripts/verify-surd-simplifier.py:
   - A constant FORM_WORDS = ('fully', 'simplest form', 'in the form'), with a comment citing SR-4 and this contract.
   - In the per-item loop (the SR-16 check at lines 244-247): a wrong option equal in value to the key now also fails unless the item's ask contains one of FORM_WORDS: "<item>: the wrong option <o> equals the answer but the ask "<ask>" names no form (SR-4)".
   - The docstring's "(the form every ask names)" and lines 17-18 say instead that the ask must name the form, with the words.
   - --selftest gains a plant: an item with the ask "Simplify" and a wrong option equal in value to its key, which must FAIL; and the same item with "Simplify fully", which must pass.

4. scripts/checker-allowlist.json: the 43 surd-simplifier B11 entries whose question's ask changed get new ids (check-banks.py's content_id changes with any field, as its docstring says: one new and one stale entry each). Re-key each one in place: the new id from check-banks.py, the same "where" and "pair", and the reason's quoted ask changed to the new ask, word for word otherwise. No entry is added or dropped beyond the re-key; the B11 count for surd-simplifier stays 81. Report the before and after counts.

5. docs/canon.md, SR-4 (line 67): after "unless the ask names the form that tells them apart (§7.1)." add: "Plain \"Simplify\" does not name it; \"Simplify fully\", \"in its simplest form\" or \"in the form …\" does (Jon, 29 Nov 2026)." Keep the table row's other cells as they are.

6. /updates/: one dated line, in plain words, as the 28 Nov lines are: "<strong><a href=\"/games/surd-simplifier/\">Surd Simplifier</a>:</strong> every question that wants the simplest form now says so (\"Simplify fully\"), because some wrong options are the right value but not fully simplified."

7. Run the surd verifier, check-banks.py and the Gate. Merge on green with python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600; record its last line and main's run IDs in home.md; run end-task from main's copy.

DO NOT TOUCH: every question's q, correct, d and WORKING; every other ask in the game; every other game; scripts/check-banks.py and scripts/bank_common.py; every other allowlist entry; schools/assets/; docs/todo.md; docs/handover/cloud.md; games/venn-diagrams-again/ and schools/assets/hcf-lcm-gen.js. Never --force.

SUCCESS CONDITION: the 69 asks read as in step 2 and nothing else in the bank changed (state how checked: a diff of the QUESTIONS object with ask fields masked is empty); the verifier fails the "Simplify" plant and passes the "Simplify fully" one, and passes the real bank; check-banks.py passes with 81 surd-simplifier B11 entries (43 of them re-keyed) and none stale; SR-4 has its sentence; /updates/ has its line; the #952 close-out is in the first commit; Gate green; merged with merge-pr.py; main green.

STOP IF: (1) The ask counts on your base differ from step 2's (33, 23, 12, 1): report them; do not change any other ask. (2) After the change, the verifier finds a question with an equal-value option whose ask still names no form: report it (an ask this contract missed). (3) check-banks.py reports a stale or new entry that is not one of the 43 re-keys, or the surd B11 count is not 81. (4) The SR-4 sentence would break the canon table's format. (5) A check still fails after your second fix (standing rule). (6) main is red when you come to merge: report it; never --override. (7) merge-pr.py can't reach GitHub, or a push is refused (never force). (8) Anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies: report it under "Decided for you", and never use it to override a STOP IF.
