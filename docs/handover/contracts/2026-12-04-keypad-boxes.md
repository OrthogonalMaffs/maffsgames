# KEYPAD-BOXES (contract, verbatim; received 4 Dec 2026)

KEYPAD-BOXES. Cloud lane. Tier: Shared (schools/assets/keypad.js and schools/assets/fraction-input.js are loaded by several games): stop at Gate green with "Ready for architect review"; Jon relays the PR to Project Claude and merges only on his "merge". Send: now (Y-SO-STEEP-BOXES #986 merged, main ebd1a53 GREEN). Branch from origin/main (b39982b or later).
From Project Claude; Jon, 4 Dec 2026 07:49 ("agreed": fraction boxes stay fractions-only, no decimal answers), after the cloud lane's #986 report flagged the keypad's "." and minus keys in the fraction boxes.
Recommended: Claude Code, Opus, high effort. Two shared components that four pages load; a silent wrong-mark path to close at the component layer, with planted faults.

TASK: Stop the shared fraction boxes silently turning a decimal into a different number (0.5 becoming 5), drop the keypad's "." key and make its minus key match ± whenever the keypad types into fraction boxes, and stop the "typing here" tag covering the fraction line.

ROOT CAUSE: Shown. schools/assets/fraction-input.js:54 digits() strips every non-digit, and the input listener (:97-101) applies it after each keystroke, so "0.5" becomes "05". With bottomOptional (Y So Steep?, games/y-so-steep/index.html:616) "05" with an empty bottom box is filled and its value is 5, so a student who means 1/2 is marked wrong for a right idea. The same strip happens from a hardware keyboard, so hiding the key alone does not close it. schools/assets/keypad.js:47 always draws "." (the KEYS table); keypad.js:58 types minus only into an empty box, while a signed fraction box toggles its sign from ± at any time (fraction-input.js:85-89, :99, :102). keypad.js:88-96 inserts the "typing here" cue straight after each target input, which in a fraction box sits over the fraction line.

CLASS CHECK: A bug class, not a Y So Steep? bug. The strip is in shared infrastructure (fraction-input.js) mounted by four pages: games/y-so-steep/index.html:616, games/possibly-maybe/index.html:463, games/who-ate-all-the-pies/index.html:521, the-6-ps/index.html:948. The keypad's behaviour on fraction-box targets is in keypad.js, mounted over fraction boxes by y-so-steep (:622), possibly-maybe (:472) and who-ate-all-the-pies (:525). So the fix goes in the two components, and no game page gains a workaround. The components learn about each other through the target element (an attribute or property fraction-input sets on its own inputs, which keypad.js reads), not through a global or a per-game option.

EXACT CHANGE:
0. Close-out of Y-SO-STEEP-BOXES (first commit, per AGENTS.md's cloud close-out rule): move docs/handover/contracts/2026-12-03-y-so-steep-boxes.md to docs/history/contracts/; in docs/handover/cloud.md record its merge: #986 squash-merged as ebd1a53 by merge-pr.py; main runs check-site 47210190848, phone-fit-full 47210190620, pages 47210188415, all success on attempt 1; plus its Record line as the lane reported it (agent Claude Code; wall n/a; review cycles 0; amendments 0; usage n/a). Keep cloud.md within AGENTS.md's entry and file size rules (archive by the repo's own script if it applies).
1. schools/assets/fraction-input.js:
   a. A "." (or ",") arriving in any box, typed, pasted or sent by the keypad, is refused: the box keeps exactly the value it had before that input event, so "0" then "." then "5" can never read as a number the student did not type as digits. Other non-digits keep their current handling (digits(), and "-" toggling the sign in signed mode).
   b. When a "." or "," is refused, the component shows this line under its boxes, in its own element inside the component, and announces it once through a polite live region: "Decimal points don't go in these boxes: type a fraction, top over bottom." It clears on the next accepted keystroke in any of its boxes and on clear(). It takes no colour-only cue and causes no sideways scroll.
   c. Each box the component creates is marked (attribute or property on the input element) as a fraction box, and, in signed mode, exposes a way for another component to toggle that group's sign exactly as the ± button does (same state, aria-label, aria-pressed, "−" slot).
   d. Default, whole, signed and bottomOptional modes otherwise unchanged: raw(), value(), filled(), clear(), mark() return exactly what they return on main for any input made only of digits (and the sign).
2. schools/assets/keypad.js:
   a. When every target passed to mount() is a fraction box (per 1c), the "." key is not drawn. The key grid has no hole and no key changes size other than to fill the "."'s place; when targets are not all fraction boxes, the keys are drawn exactly as on main.
   b. When the active target is a signed fraction box, the minus key toggles that group's sign through the hook in 1c whatever the box holds, matching ±. For every other target the minus key behaves exactly as on main (keypad.js:58).
   c. For a fraction-box target, the "typing here" cue sits where it covers neither the fraction line nor either box (for example after the whole fraction group, or above the top box); placement is your call, the simple fix. For every other target the cue is placed exactly as on main.
3. Checks (extend the existing ones; register no new Gate check):
   - scripts/test-fraction-input-js.py: 1a-1d in every mode, typed from a hardware keyboard, pasted, and from the keypad; plants, each caught: the strip restored (0.5 reads 5), the line missing, the line not cleared, the sign hook not matching ±.
   - scripts/check-keypad.py (and scripts/test-escape-keypad.py only to prove it still passes unchanged): 2a-2c; plants, each caught: "." drawn over fraction boxes, "." missing over ordinary inputs, minus refusing a filled signed box, minus changed for ordinary inputs, the cue over the fraction line.
   - scripts/verify-y-so-steep.py, scripts/verify-possibly-maybe.py, scripts/verify-who-ate-all-the-pies.py, and whatever check covers the-6-ps fraction case: pass; in Y So Steep? add one case at 390 x 844 on the keypad and one at 1280 x 800 on a keyboard: "0.5" attempted for m leaves Check off or the value unchanged, never marks 5, and shows the line.
   - Phone fit: no page above may end any measured element lower than on main at any size the verifiers measure. If dropping "." frees room, leave the 320 x 568 Stage 2 carve-out (KEYS_UNDER in scripts/verify-y-so-steep.py) in place and report the new numbers; do not widen it.
4. /updates/: one line under December 2026: "Fraction boxes no longer accept decimal points, and the keypad's minus works like ±." (word it to the page's own style if it differs; keep the meaning).
5. docs/handover/cloud.md entry for this task; the PR body says "Ready for architect review" at Gate green.

DO NOT TOUCH: any game's marking, banks, generators or answer keys (games/*/index.html only if a verifier proves a page-side reference to the old "." behaviour breaks, and then the smallest change, reported); the "/" fraction key (keys.fraction) and its typeInto rules (keypad.js:59-60); escape-room pages and engine; the help line text in Y So Steep?; the 320 x 568 carve-out (beyond reporting); Gate registration lines and timings files; docs/todo.md; the roster; listing Y So Steep? (that is Y-SO-STEEP-LIST, later).

SUCCESS CONDITION: On a fraction box, from keyboard, paste or keypad, a decimal point can never change the number read, and the student sees and hears the line; the keypad over fraction boxes has no "." key and its minus key does what ± does; the "typing here" cue no longer covers the fraction line; every page that does not use fraction boxes draws and behaves exactly as on main; all checks named above pass with their plants caught; Gate green; PR open with "Ready for architect review"; Y-SO-STEEP-BOXES closed out in the first commit; cloud.md entry written. No merge until Jon says "merge".

STOP IF: a fourth page or an escape room mounts the keypad over fraction boxes and is not listed above (report it before changing anything); any existing check or verifier needs its expected output changed for input made only of digits; the-6-ps or any page relies on "." being stripped silently; refusing "." cannot be done without changing raw()/value() for digit-only input; a phone-fit measurement gets worse anywhere; the change needs a new Gate check or a shared file not named here.

## Amendment 1: KEYPAD-BOXES-HOLD (verbatim; received 4 Dec 2026)

KEYPAD-BOXES-HOLD (review finding on #987). Cloud lane, the same session and branch as KEYPAD-BOXES, pushed to PR #987. Tier: Shared (as KEYPAD-BOXES): stop at Gate green with "Ready for architect review" again; merge only on Jon's "merge". Send: now (#987 at d8f79a3, Gate green, held for review).
From Project Claude's review of #987, 4 Dec 2026 09:06, on the lane's own report ("Typed one key at a time on a keyboard, 0 . 5 leaves "05", which reads as 5"); Jon, 07:49, fractions-only boxes. The fault is in KEYPAD-BOXES' clause 1b as Project Claude wrote it, not in the implementation.
Recommended: Claude Code, Opus, high effort. A state rule in one shared component, with plants.

TASK: Close the remaining wrong-mark path on #987: after a refused decimal point, the digits typed either side must not join into a number the student did not mean (0 . 5 must never read as 5).

ROOT CAUSE: Shown. schools/assets/fraction-input.js at d8f79a3, the input listener (:129-135): a refused point restores good ("0") and shows the line; the next digit makes "05", which is accepted, becomes good, and clears the line (:135); value() then reads parseInt("05") = 5 and filled() is true, so Check marks 5. Refusing the point alone cannot stop the digits on either side joining. KEYPAD-BOXES clause 1b told you to clear the line on the next accepted keystroke, which is what lets it through.

CLASS CHECK: The same shared component (fraction-input.js), mounted by y-so-steep, possibly-maybe, who-ate-all-the-pies and the-6-ps. The fix stays in the component; no page changes. The 6 P's (the-6-ps/index.html:1081, the fourth keypad page you reported) is accepted as covered: no different treatment.

EXACT CHANGE:
1. schools/assets/fraction-input.js: after a refused "." or ",", the box that refused it is held:
   a. it keeps its value; further digits into that box are refused (the box does not change);
   b. the line ("Decimal points don't go in these boxes: type a fraction, top over bottom.") stays shown while any box in the group is held, and is announced once per refusal, not on every refused digit;
   c. while any box in the group is held, filled() returns false in every mode (so Check stays off and nothing can be marked), whatever the other boxes hold;
   d. a held box is released only when it is emptied: DEL down to empty, the keypad's C, select-all and delete, cut, or the API's clear(). Deletions are always accepted in a held box. On release, the line clears if no other box in the group is held;
   e. the sign button / "-" toggle still works while held; other boxes in the group still take digits while one is held.
   This replaces KEYPAD-BOXES clause 1b's "clears on the next accepted keystroke". Everything else in KEYPAD-BOXES stands.
2. scripts/test-fraction-input-js.py: in every mode, by hardware keyboard and by keypad (point sent by script where the keypad has no "." key): 0 . 5 leaves "0" held, the line shown, filled() false; a further digit refused; DEL to empty releases and clears the line; then 1 over 2 typed reads 1/2 and filled() true. A held top box with the bottom box filled: filled() false. Plants, each caught: a digit accepted into a held box; the line cleared while still held; filled() true while held; release without emptying.
3. scripts/verify-y-so-steep.py: the existing "0.5" cases (390 x 844 keypad, 1280 x 800 keyboard) extended to type 0 . 5 one key at a time: Check stays off, nothing is marked, the line is shown; after DEL and typing 1 over 2, marked right.
4. docs/handover/cloud.md: replace the stale "Next: the Gate" with the current state, and record this amendment in the KEYPAD-BOXES entry (Amendments: 1, this contract).
5. PR body: add this amendment; at Gate green, "Ready for architect review".

DO NOT TOUCH: keypad.js (its KEYPAD-BOXES changes stand); any page (games/*, the-6-ps); the line's wording; the zero/minus key layout; marking, banks and verifiers other than the two named; Gate registration lines and timings files; docs/todo.md; merging.

SUCCESS CONDITION: On every fraction-box page, typing 0 . 5 by keyboard or keypad can never be marked; the student sees the line until they delete back to an empty box; digit-only input behaves exactly as at d8f79a3; the named tests pass with every plant caught; Gate green on the new head; PR #987 says "Ready for architect review"; cloud.md current. No merge.

STOP IF: any page's Check or Enter logic needs a page change to respect filled() being false while held; any existing verifier's expected output changes for digit-only input; holding cannot be done without changing raw() or value() for digit-only input; main has moved under #987 in a way that needs a merge you cannot do cleanly.
