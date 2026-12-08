D-BY-DX-INTEGRATE. Cloud lane. Tier: Medium (one game, plus six label lines in one shared file by Jon's lane exception, 8 Dec 2026 11:57): merge on green with merge-pr.py; Project Claude reviews after merge. Send: now (main GREEN on ab6c7d3, run 48051984031; main 0a84209). Home lane: idle until this evening; nothing else runs.
From Project Claude, 8 Dec 2026, from Jon's rulings of 26 Nov and 8 Dec 2026 (11:16-11:57). Built and checked against main 0a84209.
Recommended: Claude Code, Opus, high effort. A 48-question bank, a new check step, and the verifier extended to prove both.

TASK: Add Phase 2, integration, to d by dx? Why? (games/d-by-dx-why/): four new stages (6-9, 48 questions) from the attached generator patch, each with a mandatory, unscored check step, and extend its verifier to prove them.

ROOT CAUSE: Not a bug: planned Phase 2 (todo D-BY-DX, docs/todo.md:100: "Phase 2, integration, needs Project Claude's spec"; Jon's assessment AME3-004C, probably the third week of January 2027; built and played before the Christmas break). Shown on main 0a84209: the game holds stages 1-5 only (tools/d-by-dx-why/bank.py STAGES; games/d-by-dx-why/index.html:339-345 MODES, boards, STAGES; :290-294 stage buttons); the bank has no + C term kind and no integration items; the table holds the six derivative rows only (:457-464).

CLASS CHECK: Local. New content in one game: its generator, its page and its own verifier. The one shared file, schools/assets/firebase-leaderboard.js, gains six label lines only (stage-8, stage-9, pro-stage-6..pro-stage-9; stage-6 and stage-7 exist at :137), as the Pro · Stage 5 label did (:138-139, D-BY-DX-BUILD). No shared behaviour changes.

JON'S RULINGS (binding; quoted where his words matter):
- One game, differentiation then integration (26 Nov). Integration as reverse differentiation: "what do I need to differentiate to get this answer?". Every integration item has a check step differentiating the answer back, mandatory and not scored. A missing + C is a wrong answer.
- Paper A scope (17 Nov, 8 Dec): indefinite integrals only; power terms, the 5/x^2 type, roots ("they're asked to do the square root of r cubed, so they need to rewrite the roots as part of the question"), and e^(ax). No sin or cos.
- No rewriting help in either mode: "they're expected to know their index laws by this point". Pro takes away all formulae, the integration rows included.
- Stretch beyond the paper: "Paper A only uses whole numbers, that doesn't mean we shouldn't push the students to be better than the test. I have some students who need the challenge and some that struggle to pass. We need to cater to both." (three fractional-a items in stage 8.)
- The check step: three options; a wrong pick stays until put right; Next only after a right pick (agreed 8 Dec 11:32).
- Lane exception for the six label lines in firebase-leaderboard.js (8 Dec 11:57).
- The game stays unlisted (2 Dec 2026). No building over Christmas.

EXACT CHANGE:
0. First commit: close-out of MERGE-PR-JSON (#1013, squash ab6c7d3), per AGENTS.md:62. Confirm with gh api main's check-site, phone-fit-full and pages runs on ab6c7d3 and their results; if any is red or unconfirmable, STOP before step 1. Move docs/handover/contracts/2026-12-08-merge-pr-json.md to docs/history/contracts/; in cloud.md's 2026-12-08 MERGE-PR-JSON entry replace its "Next" line with a Done line in the form the Y-SO-STEEP-TIDY close-out used (merge commit, merge-pr.py and its last line, the three run IDs and results, contract moved). In the same commit: AGENTS.md:61, "GitHub's 5xx reads are retried" becomes "GitHub's 5xx and malformed (cut-off) reads are retried" (MERGE-PR-JSON's reported follow-up; nothing else in AGENTS.md changes); and save this contract verbatim as docs/handover/contracts/2026-12-08-d-by-dx-integrate.md.

1. The bank. Apply the patch at the end of this contract to tools/d-by-dx-why/bank.py (save it to a file outside the repo, then `git apply <file>`; it applies to main 0a84209 and also applies if a paste has stripped trailing spaces). Then:
   - `sha256sum tools/d-by-dx-why/bank.py` must be 47742bc3f3a93bf582c7bab21d6356f09be33d327d7a13056ca0f96d76496a91. If not, STOP: the paste was damaged; do not hand-repair the generator.
   - `python -X utf8 -I tools/d-by-dx-why/bank.py --out <file>` must print "total 108" and sha256 3c698f52c3b7ee74db0d5d29a4b123870bfa64a15becd7006c36c6f76305eb54 (the item lines as before: json.dumps(item, separators=(",", ":"), ensure_ascii=False) + "\n", generator order, UTF-8).
   - Its first 60 lines are byte-identical to the bank in the page now (Phase 1 unchanged): check with cmp and report it.
   - Embed all 108 lines as BANK, one a line, as now. Never edit an item by hand.
   What the patch adds (for the page and the verifier; the patch is the authority):
   - Term kind ["C"]: TeX "+C", always last, value 0. Every integration answer ends with it; exactly one wrong option per item lacks it, key c_missing.
   - Stages 6 "Power terms, backwards", 7 "Rewrite first, backwards" (6 fractions, 6 roots; options written back in the question's form, back: true), 8 "e to a power, backwards" (9 whole a, then 3 fractional: 1/2, 3/2, 1/3), 9 "Sums of terms, backwards". 12 each; ids s6-01..s9-12.
   - Wordings (form): "int" Find \(\displaystyle\int ...\,dx\); "wrt" Integrate ... with respect to x; "leib" dy/dx = .... Find y. 16 each across stages 6-9.
   - Working: the first line's left side is the integral (int, wrt) or the dependent letter (leib); later lines carry on with "="; the last line is the answer with + C. No line repeats the one before.
   - "check" on every integration item: three options [{key, tex, terms}]: "right" (the question's own TeX and terms), "c_kept" (the question + C), and a third, "power_kept" (stages 6, 7, 9) or "a_forgotten" (stage 8): a differentiation slip applied to the answer.
   - New error keys and ERR_STAGES: c_missing {6,7,8,9}, c_kept {6,7,8,9}, differentiated_instead {6,8,9}, divided_by_old_power {6,9}, int_sign_lost {7}, power_taken_off {7}, a_not_divided {8}, constant_lost {9}; root_upside_down gains 7; power_kept gains 6, 7, 9; a_forgotten gains 8. Integration has keys of its own where a Phase 1 line would say the wrong thing (Phase 1's power_wrong_way says "take one off the power").
   - Rows: int_axn, int_exp, int_k.

2. The page, games/d-by-dx-why/index.html:
   a. Stages 6-9 everywhere stages 1-5 are: STAGES, the stage buttons, MODES and MaffsLevel.resolve's boards (stage-6..stage-9, pro-stage-6..pro-stage-9; 18 boards in all). On the start screen a small heading above each half: "Differentiate" over 1-5, "Integrate" over 6-9 (placeholder wording for Jon). One-line descriptions under the four new buttons, placeholders in the style of 1-5: 6 "One term: add one to the power, divide by it."; 7 "Fractions and roots: rewrite as a power first."; 8 "e to a power: divide by the number."; 9 "Two or three terms, one at a time."
   b. value(): ["C"] adds 0.
   c. The table. A second table, "Integrals", two columns headed \(f(x)\) and \(\displaystyle\int f(x)\,dx\), three rows written in x: int_axn \(ax^{n}\) | \(\dfrac{ax^{n+1}}{n+1}+C\;\;(n\neq -1)\); int_exp \(e^{ax}\) | \(\dfrac{1}{a}e^{ax}+C\); int_k \(k\) | \(kx+C\). An integration item shows the Integrals table where a differentiation item shows the derivative table (the same panel, the same fold and large-screen rules); a wrong answer shows the item's rows as now. Pro hides both tables; a wrong answer in Pro shows the needed rows afterwards, as now. No index-law rows anywhere.
   d. The graph, integration items: f (the question) is drawn with the question; once answered, right or wrong, F (the answer with C = 0) is drawn over it in the second colour, with a small label "C = 0" by F. Never a decoy. The same plot.js call as now.
   e. The check step, integration items only. After the answer is marked and the working shown, Next stays hidden and a check card appears under the working: the line "Check: differentiate the answer." and \(\dfrac{d}{dx}\left(\text{answer}\right) =\) in the item's own letter and the answer's TeX, then the three check options, shuffled, each marked by dataset.val = its TeX. A wrong pick shows that key's LINES line under the card and stays pickable; a right pick shows "That's the question: it checks." and Next appears. Never scored: no change to the run's score, results, leaderboard submission or analytics answer events (if the page sends one per answer, the check sends none). The rules for right answers waiting for Next stay as they are.
   f. LINES gains one placeholder line per new key (Project Claude's; Jon writes the real ones after playing):
      c_missing: "Every integral needs + C: any number differentiates to 0, so you can't tell it was ever there."
      c_kept: "A number on its own differentiates to 0, so the + C disappears."
      differentiated_instead: "That's differentiating. Integrating is the reverse: whatever differentiating multiplies by, integrating divides by."
      divided_by_old_power: "Add one to the power first, then divide by the new power, not the old one."
      int_sign_lost: "The new power is negative, so dividing by it flips the sign."
      power_taken_off: "Integrating adds one to the power, even when it's negative or a fraction: -2 goes to -1, and 3/2 to 5/2."
      a_not_divided: "Divide by the number in the power. The power stays the same; the number in front changes."
      constant_lost: "A number on its own integrates too: it gets the letter, so 5 becomes 5x."
      Every existing line is unchanged.
   g. Page text: og:title (:10) and <title> (:17) "Differentiation Game – Level 3 Maths" become "Differentiation and Integration Game – Level 3 Maths"; the sub (:275) becomes "Differentiation and integration for Level 3 engineers: the power rule, roots and fractions, sin and cos, e and ln, and back again. The table is there; Pro takes it away." (placeholder; Jon's tagline replaces it). The meta description (:8) gains integration in the same register. The Pro switch's text stays.
   h. Every layout rule the page holds now holds for stages 6-9 and for the check card: above the fold at the sizes the verifier measures (Next and the check card included), the two-column layout from 1024 px, Aa. If the check card cannot fit a size, apply SR-31's layout default (park with measurements, list it) and carry on.

3. schools/assets/firebase-leaderboard.js, after the 'pro-stage-5' line (:139), one comment and the six labels, nothing else:
   // d by dx? Why? integration, stages 8-9 and Pro 6-9 (contract D-BY-DX-INTEGRATE; Jon's lane exception, 8 Dec 2026, 11:57).
   'stage-8':'Stage 8','stage-9':'Stage 9',
   'pro-stage-6':'Pro · Stage 6','pro-stage-7':'Pro · Stage 7','pro-stage-8':'Pro · Stage 8','pro-stage-9':'Pro · Stage 9',
   (· is U+00B7, as the existing Pro labels.) If any of these keys already has a label, add only the missing ones and report it.

4. scripts/verify-d-by-dx-why.py, extended in its own style (it never runs or imports the generator):
   - SHA256 becomes 3c698f52c3b7ee74db0d5d29a4b123870bfa64a15becd7006c36c6f76305eb54; 108 items, 12 a stage in nine stages; forms 20/20/20 in stages 1-5 and 16/16/16 in 6-9.
   - Every integration item: its answer, rebuilt in sympy from its terms with C as 0, differentiates (sympy) to the question; the answer ends in + C; every decoy recomputed from its err key and the question's terms by this script's own model of that error; exactly one option lacks + C and it is c_missing; no two options equal in value unless they differ only by + C; no decoy that has + C is a true integral of the question (sympy).
   - The check: "right" is the question's TeX and terms; c_kept is the question + C; the third recomputed from its key applied to the answer; three distinct TeX strings; its keys allowed by ERR_STAGES for the stage.
   - Every TeX string (prompts, options, check options, working sides) re-rendered by this script's own formatter and read back to its value, as for Phase 1, with + C and the integral sign in the reader; every working line equal in sympy to the integral (its first line's right side, where it is one, integrated) or the answer up to + C; the last line is the answer.
   - LINES keys equal ERR_STAGES keys; every key used (decoys and checks) has a line.
   - Play units: every stage 6-9 to the end, with the table and in Pro; on an integration item, a wrong answer and a right answer each draw F over f and show the check card; Next is absent until the check's right option is picked; a wrong check pick shows its line, changes no score and leaves Next absent; the run's score and leaderboard submission ignore the check. The Integrals table shows on integration items, the derivative table on differentiation items, neither in Pro.
   - The fold and size units extended to stages 6-9 and the check card, at the sizes the script already uses.
   - Fault-injection self-test extended: at least (i) a check step that lets Next appear before a right pick, (ii) an answer with its + C dropped, (iii) a decoy that is a true integral, (iv) a check pick that changes the score; each must be caught.

5. Records:
   - .claude/rules/game-roster.md row 117: Differentiation and integration, nine stages × 12 (108 questions), the check step, the Integrals table, "contracts D-BY-DX-BUILD, 26 Nov 2026, and D-BY-DX-INTEGRATE, 8 Dec 2026". Keep the row's cell count.
   - docs/todo.md row D-BY-DX: Phase 2 built (this contract, PR number); what is left for Jon: play stages 6-9 with Pro off and on, write the LINES lines (Phase 1's and Phase 2's), the tagline and the look, rule on listing. Under AGENTS.md's TODO-TRIM rule.
   - /updates/: none (the game is unlisted).
   - cloud.md entry with "Decided for you" (cloud.md is at 20,057 bytes on 0a84209: if your entry takes it past 20 KiB, that is a warning while older entries are archivable (AGENTS.md:71) and main archives it; never trim or archive it by hand). PR body lists the close-out it carries. Merge on green: `python -X utf8 scripts/merge-pr.py <n> --watch --wait 3600`; report its last line. Report for Jon: one line per step, and the URL to play: https://maffsgames.co.uk/games/d-by-dx-why/

DO NOT TOUCH: stages 1-5's items, wording, working, LINES lines and behaviour (the first 60 bank lines must stay byte-identical); the generator beyond the patch; every other game; schools/assets/ except the six label lines; firebase/database.rules.json (it accepts the keys already: [a-z0-9-]{1,40}); leaderboards/index.html (the game is unlisted); canon; AGENTS.md beyond the one phrase in step 0; docs/handover/home.md; scripts/merge-pr.py and every other gate file; /updates/; the Apps Script dashboard; Gate registration lines and timings files; docs/audits/REGISTER.md (generated). No force-push, no hard reset, no --override.

SUCCESS CONDITION: MERGE-PR-JSON closed out with its three main runs confirmed; bank.py's SHA-256 47742bc3...96a91 and its output "total 108", sha256 3c698f52...5eb54, first 60 lines unchanged; stages 6-9 playable with and without Pro, each integration item drawing F over f and holding Next behind the check step; the six labels in place; verify-d-by-dx-why.py passes with the integration units and the four planted faults caught; merged with merge-pr.py, main green; roster, todo and cloud.md updated.

STOP IF: any of main's runs on ab6c7d3 is red or unconfirmable; the patch does not apply or bank.py's SHA-256 differs (never hand-repair it); the generator's output is not total 108 with sha256 3c698f52...5eb54, or its first 60 lines differ from the page's bank; sympy shows any integration answer wrong or any decoy right (report the item; change nothing in the bank); a needed change reaches a shared file beyond the six labels; a check fails after your second fix (standing rule); main is red when you come to merge (no --override); a push is refused (never force); anything in docs/history/contracts/2026-10-27-standing-stop-rules.md applies (layout that will not fit: park with measurements, list it, carry on).

THE PATCH (tools/d-by-dx-why/bank.py, against main 0a84209):
--- a/tools/d-by-dx-why/bank.py
+++ b/tools/d-by-dx-why/bank.py
@@ -1,7 +1,8 @@
 #!/usr/bin/env python3
-"""d by dx? Why?: question bank generator, Phase 1, differentiation (Project Claude, 26 Nov 2026). Deterministic: no randomness.
+"""d by dx? Why?: question bank generator (Project Claude). Phase 1, differentiation, stages 1-5 (26 Nov 2026); Phase 2,
+integration, stages 6-9 (8 Dec 2026). Deterministic: no randomness. Phase 1's 60 item lines are unchanged by Phase 2.
 
-Five stages of 12 items, Level 3 (EAL AME3-004, assessment 004C). Built to the item TYPES of Jon's paper, never its wording
+Nine stages of 12 items, Level 3 (EAL AME3-004, assessment 004C). Built to the item TYPES of Jon's paper, never its wording
 or numbers. Every expression is held as a list of terms; TeX is written from the terms here, and the page shows only the
 TeX. Every distractor comes from a named error (canon SR-4) and carries that error's key, so the page can show its line.
 
@@ -11,6 +12,7 @@
   ["exp", c, a]      c * e^(a v)       ["ln", c, a]        c * ln(a v)
   ["over", c, d]     c / (d v)         ["recipln", c, a]   c / ln(a v)
   ["xexp", c, a]     c * v * e^(a v - 1)   ["overpow", c, d, m]   c / (d v^m)
+  ["C"]              + C, the constant of integration (Phase 2): always last, value 0 on every graph and check
 Options are TeX strings; dataset.val is the answer's or decoy's "tex" exactly.
 """
 import hashlib
@@ -19,8 +21,12 @@
 import sys
 from fractions import Fraction as F
 
-STAGES = {1: "Power terms", 2: "Rewrite first", 3: "Sin and cos", 4: "e and ln", 5: "Sums of terms"}
+STAGES = {1: "Power terms", 2: "Rewrite first", 3: "Sin and cos", 4: "e and ln", 5: "Sums of terms",
+          6: "Power terms, backwards", 7: "Rewrite first, backwards", 8: "e to a power, backwards", 9: "Sums of terms, backwards"}
 FORMS = ["wrt", "leib", "fn"]
+# Phase 2's three wordings (8 Dec 2026): "Find the integral", "Integrate ... with respect to", and Jon's reverse
+# differentiation, "dy/dx = ... Find y" (26 Nov 2026: "what do I need to differentiate to get this answer?").
+IFORMS = ["int", "wrt", "leib"]
 # The dependent letter for the wrt and leib forms (Jon, 27 Nov 2026: "we need students to not always look at x and y"):
 # A for r, as the mock's A = 3r^2; s for every other t item; y otherwise. The fn form always uses f.
 def dep(v, k):
@@ -86,6 +92,8 @@
 
 
 def term_tex(t, v, lead, back=False):
+    if t[0] == "C":
+        return "+C"
     k, args = t[0], [F(x) for x in t[1:]]
     c = args[0]
     if back and k == "pow":
@@ -125,6 +133,8 @@
 def value(terms, x):
     s = 0.0
     for t in terms:
+        if t[0] == "C":
+            continue
         k, a = t[0], [float(F(y)) for y in t[1:]]
         c = a[0]
         s += {"const": lambda: c, "pow": lambda: c * x ** a[1], "sin": lambda: c * math.sin(a[1] * x),
@@ -198,7 +208,7 @@
         return -2 / a, 1 / a, "num"                         # e^(at) from e^-2 to e^1 of its size
     if k == "ln":
         return 0.2, 4.0, "num"                              # ln needs a positive letter
-    if stage == 2:
+    if stage in (2, 7):
         n = F(q[0][2])
         if n < 0:
             return max(0.5, float(-n) / READABLE), 3.0, "num"   # clear of the asymptote at 0, f' within READABLE of f
@@ -337,6 +347,163 @@
         add(5, v, FORMS[i % 3], qt, None, ans, decoys, work, ["x", "axn"])
 
 
+# ================================================================================================ Phase 2: integration
+# Project Claude, 8 Dec 2026, from Jon's rulings (26 Nov and 8 Dec 2026): indefinite integrals only; power terms, the
+# rewrite-first type (fractions and roots: the paper asks for the integral of the square root of r cubed) and e^(av);
+# no sin or cos; a missing + C is a wrong answer, so c_missing is one of the three wrong options in every item; every
+# item carries a check, differentiating the answer back (mandatory, never scored). Stage 8 stretches past the paper
+# with three fractional a (Jon, 11:34: "push the students to be better than the test").
+C = ["C"]
+
+
+def plusC(terms):
+    return terms + [C]
+
+
+def ibody(qt, q):
+    """The integrand inside an integral sign: a sum in brackets."""
+    return rf"\left({qt}\right)" if len(q) > 1 else qt
+
+
+def iprompt(form, v, qt, q, y):
+    if form == "int":
+        return rf"Find \(\displaystyle\int {ibody(qt, q)}\,d{v}\)"
+    if form == "wrt":
+        return rf"Integrate \({qt}\) with respect to \({v}\)"
+    return rf"\(\dfrac{{d{y}}}{{d{v}}} = {qt}\). Find \({y}\)"
+
+
+def up(c, n, v, lead=True):
+    """c v^n integrated, before tidying: the power goes up by one, then divide by the new power."""
+    c, m = F(c), F(n) + 1
+    sign = "-" if c < 0 else ("" if lead else "+")
+    a = abs(c)
+    num = ("" if a == 1 else frac_tex(a)) + f"{v}^{{{frac_tex(m)}}}"
+    return sign + r"\dfrac{%s}{%s}" % (num, frac_tex(m))
+
+
+def check_of(q, F_terms, v, back, third):
+    """The check: differentiate the answer. Options: the question (right), the question + C (c_kept), and one
+    differentiation slip applied to the answer: power_kept (multiplied by the power, kept it) or a_forgotten."""
+    if third == "power_kept":
+        slip = [T("pow", F(t[1]) * F(t[2]), F(t[2])) for t in F_terms]
+    else:
+        slip = [T("exp", F(t[1]), F(t[2])) for t in F_terms]   # a_forgotten: e^(av) differentiated without the a
+    return [{"key": "right", "tex": tex(q, v, back), "terms": q},
+            {"key": "c_kept", "tex": tex(plusC(q), v, back), "terms": plusC(q)},
+            {"key": third, "tex": tex(slip, v, back), "terms": slip}]
+
+
+def iadd(stage, v, form, q, F_terms, decoys, steps, rows, third, back=False):
+    """One integration item. F_terms: the answer without + C. steps: (label, rhs) board lines up to the tidied answer;
+    "write it back" (back only) and "+ C" are added here, so the chain always ends on the answer."""
+    n = sum(1 for i in items if i["stage"] == stage) + 1
+    y = dep(v, n)
+    qt = tex(q, v, back)
+    answer = plusC(F_terms)
+    ans_tex = tex(answer, v, back)
+    if back:
+        steps = steps + [("write it back", tex(F_terms, v, True))]
+    steps = steps + [("+ C: any number differentiates to 0", ans_tex)]
+    steps = [s for k, s in enumerate(steps) if k == 0 or s[1] != steps[k - 1][1]]   # no line repeats the one before
+    lhs = y if form == "leib" else rf"\int {ibody(qt, q)}\,d{v}"
+    assert steps[-1][1] == ans_tex
+    items.append({"id": f"s{stage}-{n:02d}", "stage": stage, "var": v, "form": form, "dep": y, "q": q, "qtex": qt,
+                  "prompt": iprompt(form, v, qt, q, y),
+                  "graph": graph(stage, q, F_terms),
+                  "answer": {"tex": ans_tex, "terms": answer},
+                  "decoys": [{"err": e, "tex": tex(t, v, back), "terms": t} for e, t in decoys],
+                  "back": back,
+                  "rows": rows,
+                  "working": [{"why": w, "lhs": lhs if k == 0 else "", "rhs": r} for k, (w, r) in enumerate(steps)],
+                  "check": check_of(q, F_terms, v, back, third)})
+
+
+def stage6():
+    for i, (v, a, n) in enumerate([("x", 6, 2), ("t", 4, 3), ("r", 5, 4), ("x", 3, 1), ("t", 2, 4), ("z", 12, 3),
+                                   ("x", 8, 1), ("r", 9, 2), ("t", 5, 2), ("x", -6, 5), ("t", 7, 1), ("z", 10, 4)]):
+        a, n = F(a), F(n)
+        Fa = [T("pow", a / (n + 1), n + 1)]
+        iadd(6, v, IFORMS[i % 3], [T("pow", a, n)], Fa,
+             [("differentiated_instead", plusC([T("pow", a * n, n - 1)])),
+              ("divided_by_old_power", plusC([T("pow", a / n, n + 1)])),
+              ("c_missing", Fa)],
+             [("add one to the power, divide by the new power", up(a, n, v)), ("tidy up", tex(Fa, v))],
+             ["int_axn"], "power_kept")
+
+
+def stage7():
+    # Fractions: a / v^n, n = 2..4, as a power a v^-n.
+    for i, (v, a, n) in enumerate([("x", 5, 2), ("r", 8, 3), ("t", 9, 4), ("x", 2, 3), ("z", 3, 4), ("t", -4, 2)]):
+        a, p = F(a), F(-n)
+        q = [T("pow", a, p)]
+        Fa = [T("pow", a / (p + 1), p + 1)]
+        iadd(7, v, IFORMS[i % 3], q, Fa,
+             [("int_sign_lost", plusC([T("pow", -a / (p + 1), p + 1)])),
+              ("power_taken_off", plusC([T("pow", a / (p - 1), p - 1)])),
+              ("c_missing", Fa)],
+             [("rewrite as a power", rf"\int {tex(q, v)}\,d{v}"),
+              ("add one to the power, divide by the new power", up(a, p, v)), ("tidy up", tex(Fa, v))],
+             ["int_axn"], "power_kept", back=True)
+    # Roots: c times the k-th root of v^m, as a power c v^(m/k). (r, 1, 3, 2) is the paper's own type.
+    for i, (v, c, m, k) in enumerate([("r", 1, 3, 2), ("x", 1, 1, 2), ("t", 3, 1, 2), ("x", 5, 3, 2), ("z", 1, 1, 3),
+                                      ("r", 4, 1, 3)]):
+        c, p = F(c), F(m, k)
+        q = [T("pow", c, p)]
+        Fa = [T("pow", c / (p + 1), p + 1)]
+        u = 1 / p   # root_upside_down: the root read as v^(k/m), then integrated correctly
+        iadd(7, v, IFORMS[(i + 1) % 3], q, Fa,
+             [("root_upside_down", plusC([T("pow", c / (u + 1), u + 1)])),
+              ("power_taken_off", plusC([T("pow", c / (p - 1), p - 1)])),
+              ("c_missing", Fa)],
+             [("root to a power: its number on the bottom", rf"\int {tex(q, v)}\,d{v}"),
+              ("add one to the power, divide by the new power", up(c, p, v)), ("tidy up", tex(Fa, v))],
+             ["int_axn"], "power_kept", back=True)
+
+
+def stage8():
+    # Nine with a whole number in the power, the paper's own type, then three with a fraction (Jon, 8 Dec 11:34).
+    # a stays between 1/4 and 4: f and its integral differ in height by exactly a factor of a (READABLE).
+    for i, (v, c, a) in enumerate([("x", 1, 3), ("t", 6, 3), ("z", 4, 2), ("x", 3, 2), ("t", 1, 4), ("r", 8, 4),
+                                   ("t", 12, 4), ("x", 9, 3), ("t", -6, 2),
+                                   ("x", 1, F(1, 2)), ("z", 3, F(3, 2)), ("r", 2, F(1, 3))]):
+        c, a = F(c), F(a)
+        Fa = [T("exp", c / a, a)]
+        E = rf"e^{{{ang(a, v)}}}"
+        sign = "-" if c < 0 else ""
+        first = sign + r"\dfrac{%s}{%s}%s" % (frac_tex(abs(c)), frac_tex(a), E)
+        why = ("divide by the %s; the power stays" % fs(a)) if a.denominator == 1 else \
+              ("dividing by %s is multiplying by %s; the power stays" % (fs(a), fs(1 / a)))
+        iadd(8, v, IFORMS[i % 3], [T("exp", c, a)], Fa,
+             [("differentiated_instead", plusC([T("exp", c * a, a)])),
+              ("a_not_divided", plusC([T("exp", c, a)])),
+              ("c_missing", Fa)],
+             [(why, first), ("tidy up", tex(Fa, v))],
+             ["int_exp"], "a_forgotten")
+
+
+def stage9():
+    # q v^n + p v (+ k), descending powers (Jon, 27 Nov 2026, 21:47). A number on its own integrates to k v.
+    for i, (v, q, n, p, k) in enumerate([("x", 3, 2, 4, None), ("t", 4, 3, 6, None), ("x", 6, 2, 2, 5),
+                                         ("r", 8, 3, 10, None), ("t", 9, 2, 4, -3), ("x", 5, 4, 6, 2),
+                                         ("z", 12, 3, 8, None), ("t", 3, 2, -2, 7), ("x", 10, 4, 4, None),
+                                         ("r", 6, 2, 8, -1), ("t", 4, 3, 2, 6), ("x", 9, 2, -6, 4)]):
+        q, n, p = F(q), F(n), F(p)
+        qt = [T("pow", q, n), T("pow", p, 1)] + ([T("const", k)] if k is not None else [])
+        Fa = [T("pow", q / (n + 1), n + 1), T("pow", p / 2, 2)] + ([T("pow", k, 1)] if k is not None else [])
+        wrong_div = [T("pow", q / n, n + 1), T("pow", p, 2)] + ([T("pow", k, 1)] if k is not None else [])
+        decoys = [("c_missing", Fa), ("divided_by_old_power", plusC(wrong_div))]
+        if k is not None:
+            decoys.append(("constant_lost", plusC(Fa[:2])))
+        else:
+            decoys.append(("differentiated_instead", plusC([T("pow", q * n, n - 1), T("const", p)])))
+        first = up(q, n, v) + up(p, 1, v, lead=False) + ("" if k is None else term_tex(T("pow", k, 1), v, False))
+        iadd(9, v, IFORMS[i % 3], qt, Fa, decoys,
+             [("each term on its own" + ("; a number on its own gets the letter" if k is not None else ""), first),
+              ("tidy up", tex(Fa, v))],
+             ["int_axn", "int_k"] if k is not None else ["int_axn"], "power_kept")
+
+
 # The start screen (Jon, 27 Nov 2026, 18:48-18:50): two pens draw f and f' together, always at the same x, so f''s pen
 # crests a hill exactly as f''s pen crosses the axis; three pairs in turn, looping, each left to settle before the next;
 # each pair's equations written in as its pens finish. None of them may be a question in the game (checked below).
@@ -380,40 +547,75 @@
 
 
 # Which stages each named error may appear in: a key's feedback line is written for these stages only.
+# Phase 2 (8 Dec 2026): a key's line must be true in every stage listed. Integration's slips get keys of their own where
+# a Phase 1 line would say the wrong thing (power_taken_off, int_sign_lost, a_not_divided). The check's keys are here
+# too: c_kept, and power_kept and a_forgotten, whose Phase 1 lines are true of differentiating an answer back.
 ERR_STAGES = {
-    "power_kept": {1, 2, 5}, "coeff_lost": {1, 5}, "new_power_used": {1}, "kept_variable": {1, 5}, "treated_as_constant": {1},
-    "sign_lost": {2}, "power_wrong_way": {2}, "bottom_differentiated": {2}, "root_upside_down": {2},
-    "a_forgotten": {3, 4}, "sign_slip": {3}, "a_dropped_from_angle": {3},
+    "power_kept": {1, 2, 5, 6, 7, 9}, "coeff_lost": {1, 5}, "new_power_used": {1}, "kept_variable": {1, 5}, "treated_as_constant": {1},
+    "sign_lost": {2}, "power_wrong_way": {2}, "bottom_differentiated": {2}, "root_upside_down": {2, 7},
+    "a_forgotten": {3, 4, 8}, "sign_slip": {3}, "a_dropped_from_angle": {3},
     "integrated_instead": {4}, "power_rule_used": {4}, "a_kept": {4}, "a_divided": {4}, "ln_flipped": {4},
     "constant_kept": {5},
+    "c_missing": {6, 7, 8, 9}, "c_kept": {6, 7, 8, 9}, "differentiated_instead": {6, 8, 9}, "divided_by_old_power": {6, 9},
+    "int_sign_lost": {7}, "power_taken_off": {7}, "a_not_divided": {8}, "constant_lost": {9},
 }
-ROWS = ["x", "axn", "sin", "cos", "exp", "ln"]
+ROWS = ["x", "axn", "sin", "cos", "exp", "ln", "int_axn", "int_exp", "int_k"]
 
 
 def bank():
     items.clear()
     stage1(); stage2(); stage3(); stage4(); stage5()
+    stage6(); stage7(); stage8(); stage9()
     return list(items)
 
 
 # ------------------------------------------------------------------------------------------------ checks
+def has_C(terms):
+    return any(t[0] == "C" for t in terms)
+
+
 def check(bank_items):
     from collections import Counter
-    assert Counter(i["stage"] for i in bank_items) == {1: 12, 2: 12, 3: 12, 4: 12, 5: 12}
-    assert len({i["id"] for i in bank_items}) == 60 and len({i["prompt"] for i in bank_items}) == 60
+    assert Counter(i["stage"] for i in bank_items) == {s: 12 for s in range(1, 10)}
+    assert len({i["id"] for i in bank_items}) == 108 and len({i["prompt"] for i in bank_items}) == 108
     for it in bank_items:
+        integ = it["stage"] >= 6
         opts = [it["answer"]] + it["decoys"]
         assert len(it["decoys"]) == 3 and len({o["tex"] for o in opts}) == 4, it["id"]
+        h = 1e-6
         for x in POINTS:
-            h = 1e-6
-            d = (value(it["q"], x + h) - value(it["q"], x - h)) / (2 * h)
-            assert abs(d - value(it["answer"]["terms"], x)) < 1e-4 * max(1, abs(d)), (it["id"], x)
+            if integ:   # the answer differentiates to the question (+ C is 0 here)
+                d = (value(it["answer"]["terms"], x + h) - value(it["answer"]["terms"], x - h)) / (2 * h)
+                want = value(it["q"], x)
+            else:       # the question differentiates to the answer
+                d = (value(it["q"], x + h) - value(it["q"], x - h)) / (2 * h)
+                want = value(it["answer"]["terms"], x)
+            assert abs(d - want) < 1e-4 * max(1, abs(want)), (it["id"], x)
         for i in range(4):
             for j in range(i + 1, 4):
                 gap = max(abs(value(opts[i]["terms"], x) - value(opts[j]["terms"], x)) for x in POINTS)
-                assert gap > 1e-3, (it["id"], opts[i]["tex"], opts[j]["tex"])
+                # integration: c_missing equals the answer in value and differs from it by + C alone
+                assert gap > 1e-3 or (integ and has_C(opts[i]["terms"]) != has_C(opts[j]["terms"])), \
+                    (it["id"], opts[i]["tex"], opts[j]["tex"])
         for d in it["decoys"]:
             assert it["stage"] in ERR_STAGES[d["err"]], (it["id"], d["err"])
+        if integ:
+            assert has_C(it["answer"]["terms"]) and it["answer"]["terms"][-1] == ["C"], it["id"]
+            lacking = [d["err"] for d in it["decoys"] if not has_C(d["terms"])]
+            assert lacking == ["c_missing"], (it["id"], lacking)
+            for d in it["decoys"]:
+                assert not has_C(d["terms"]) or d["terms"][-1] == ["C"], (it["id"], d["err"])
+            ck = it["check"]
+            assert [o["key"] for o in ck][:2] == ["right", "c_kept"] and len(ck) == 3, it["id"]
+            assert ck[0]["tex"] == it["qtex"] and ck[0]["terms"] == it["q"], it["id"]
+            for o in ck[1:]:
+                assert it["stage"] in ERR_STAGES[o["key"]], (it["id"], o["key"])
+            assert len({o["tex"] for o in ck}) == 3, it["id"]
+            gap = max(abs(value(ck[0]["terms"], x) - value(ck[2]["terms"], x)) for x in POINTS)
+            assert gap > 1e-3, (it["id"], ck[2]["tex"])
+        else:
+            assert "check" not in it and not has_C(it["answer"]["terms"]), it["id"]
+        assert it["working"][-1]["rhs"] == it["answer"]["tex"], it["id"]
         assert it["rows"] and set(it["rows"]) <= set(ROWS)
         assert readable(it) <= READABLE + 1e-9, (it["id"], round(readable(it), 2))
         lo, hi = it["graph"]["x"]
@@ -421,8 +623,9 @@
             for terms in (it["q"], it["answer"]["terms"]):
                 yv = value(terms, x)
                 assert math.isfinite(yv) and it["graph"]["y"][0] <= yv <= it["graph"]["y"][1], (it["id"], x)
-    from collections import Counter as C
-    assert set(C(i["form"] for i in bank_items).values()) == {20}, C(i["form"] for i in bank_items)
+    p1 = Counter(i["form"] for i in bank_items if i["stage"] <= 5)
+    p2 = Counter(i["form"] for i in bank_items if i["stage"] >= 6)
+    assert set(p1.values()) == {20} and set(p2.values()) == {16} and set(p2) == set(IFORMS), (p1, p2)
     return True
