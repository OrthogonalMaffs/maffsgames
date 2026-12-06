STM-WORDING. Cloud lane. Tier: Small: merge on green with merge-pr.py (no hold); Project Claude reviews after merge. Send: now (main 99a4343; home lane idle). Branch from origin/main (99a4343 or later). FRACTION-SPLIT (Shared) waits for this to merge.
From Project Claude; Jon, 5 Dec 2026 10:11 (playing on his phone: "Wording alert on spot the muppet. 'one angle' is not nearly precise enough."), 10:12 ("yes please": the stm_gcse_040 wording below and a read of all 120 items), 20:48 ("yes that is fine": stm_gcse_014 below). Project Claude read all 120 items on 5 Dec: every key and distractor right; these two are the only wording faults.
Recommended: Claude Code, Sonnet, low effort. Two items' text in one bank; keys and options unchanged.

TASK: Make two Spot the Muppet items say exactly which angle or side they mean, without changing any key, option or the muppet's mistake.

ROOT CAUSE: Shown (games/spot-the-muppet/index.html at 99a4343). The game is text only, no diagram. stm_gcse_040 (:416): "Two parallel lines are crossed by another line. One angle is 70°, so its alternate angle (the Z shape) is 180 − 70 = 110°." A transversal makes a 70° and a 110° angle at each crossing, so "one angle" does not fix which angle is meant, and "its alternate angle" can be read as 110°, the muppet's answer. stm_gcse_014 (:364): "Right triangle: opposite = 6cm, hypotenuse = 10cm. cos θ = ..." names "opposite" before θ, so it is not said what the side is opposite.

CLASS CHECK: Local. Wording of two items in one game's bank. Project Claude checked the other angle items (:279, :303, :305, :390) and all 120 items: none other is imprecise. The verifier already recomputes every key independently (stm_gcse_040 :143, stm_gcse_014 :120).

EXACT CHANGE:
0. Close-out of IPAD-LINE (#1003) in your first commit, per AGENTS.md's cloud close-out rule: docs/handover/contracts/2026-12-05-ipad-line.md to docs/history/contracts/; cloud.md: its Done line (squash 9c4009e, merge-pr.py exit 0, main's runs on 9c4009e: check-site 47507173927, phone-fit-full 47507173920, pages 47507172378, confirmed with gh api; if any is red or unconfirmable, STOP before step 1). In the same commit save this contract verbatim as docs/handover/contracts/2026-12-05-stm-wording.md.
1. games/spot-the-muppet/index.html, stm_gcse_040 (:416), in the file's own escaping (° for °, − for −):
   advice, verbatim: Two parallel lines are crossed by a transversal, making a Z shape. The angle in the top corner of the Z is 70°, so the angle in the bottom corner is 180 − 70 = 110°.
   explanation, verbatim: The two corners of a Z are alternate angles, and alternate angles are equal, so the bottom corner is 70° too. Co-interior angles (the C shape) are the ones that add up to 180°.
   Options, key, topic, character and huffyResponse unchanged.
2. games/spot-the-muppet/index.html, stm_gcse_014 (:364), advice only, verbatim (same escaping; θ is θ, ⁻¹ is ⁻¹, ÷ is ÷):
   A right-angled triangle: the side opposite θ is 6 cm and the hypotenuse is 10 cm. cos θ = opp ÷ hyp = 6 ÷ 10 = 0.6. θ = cos⁻¹(0.6) = 53.1°.
   Everything else in the item unchanged.
3. /updates/: under December 2026's Fixed, a 5 Dec line, verbatim: Spot the Muppet: two questions now say exactly which angle or side they mean (parallel lines, and a right-angled triangle).
4. Cloud.md entry; merge on green.

DO NOT TOUCH: every other item; keys, options and distractors of both items; scripts/verify-spot-the-muppet.py unless it holds either old advice string verbatim (then update that string only, and report it); the game's code; the home lane's files; Gate registration lines and timings files; docs/audits/REGISTER.md (generated).

SUCCESS CONDITION: IPAD-LINE closed out; both items read verbatim as above; verify-spot-the-muppet.py passes unchanged (every equation in the advice still holds, every key recomputed); the /updates/ line live verbatim; Gate green; merged; cloud.md entry written.

STOP IF: #1003's main runs are red or unconfirmable; the verifier fails on the new wording (report the check and its message; do not reword or loosen); any key or option would change.
