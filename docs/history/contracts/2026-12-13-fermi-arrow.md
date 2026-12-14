FERMI-ARROW (Project Claude, Sun 13 Dec 2026, 20:30). Hello, and thank you, please.
Model: Sonnet, effort low (one character in one line, plus a verifier check).
LANE: cloud. START: now. One PR, branched from current origin/main. Tier: Small.
CLAIM: fermi-lab is listed. Claim it in scripts/answer-lock-state.json's cloud-remaining list in its own pushed commit first (docs/rules/games.md); release it in this PR. The home lane's NEW-LOOK-REST is running (about 13th of 63; fermi-lab is later on its list): if docs/handover/home.md or an open PR shows fermi-lab in progress, STOP.
CLOSE-OUT (AGENTS.md cloud close-out rule), in the first commit after the claim: move the five FERMI-CORE contract files docs/handover/contracts/2026-12-13-fermi-core.md, -a1.md, -a2.md, -a3.md and -a4.md to docs/history/contracts/ and record: #1046 squash-merged as 78a748d via merge-pr.py (exit 0); Gate 49108829293; main on 78a748d check-site 49112036502, success.
MAIN IS RED (not yours): check-site run 49151338639 on a33b69b failed at "Set up job" (a GitHub runner failure). Jon is starting a fresh check-site run on main by hand. merge-pr.py refuses while main is red: if main is still red when your Gate is green, wait with merge-pr.py --watch in the foreground; never --override (Jon gives none).
Save this contract verbatim as docs/handover/contracts/2026-12-13-fermi-arrow.md in the close-out commit.

TASK: Make Fermi Lab's follow-up Continue button show "Continue →" instead of the literal text "Continue →", and make the game's verifier catch any raw escape code shown to a student.

ROOT CAUSE: Shown on main 5f63456. games/fermi-lab/index.html:332 writes the escape inside HTML markup: <button class="next-btn" id="fuContBtn" ...>Continue →</button>. → is a JavaScript string escape; in HTML it is not translated, so the button shows the six characters "→" (Jon's screenshot, 13 Dec 2026, 20:22). The four other uses on the page (:717, :820, :824, :917) are inside JavaScript strings and display correctly. verify-fermi-lab.py plays the follow-up but never checks the text it shows.

CLASS CHECK: Local. A site-wide scan of markup lines for a \uXXXX escape found only this line (the gradient-hunter matches at :1086-1087 are inside JavaScript template literals, where escapes work). The prevention belongs in this game's own verifier, which already plays every screen of the follow-up.

EXACT CHANGE:
1. games/fermi-lab/index.html:332: replace "Continue →" with "Continue →" (the real arrow character, U+2192, as the rest of the site's markup writes it). Nothing else in the page changes.
2. scripts/verify-fermi-lab.py, in the IN CHROMIUM play: on every screen it visits (game, results, follow-up Step 1 and Step 2, end), read document.body.innerText and fail if it contains a backslash followed by u and four hex digits (regex \\u[0-9a-fA-F]{4}), naming the screen and the text. Add a planted case to --selftest (a button whose markup text is "Go →" must fail). Update the docstring.
3. /updates/: no line (a display fix). docs/handover/cloud.md: one short entry (the file is 17,244 bytes) with the live link https://maffsgames.co.uk/games/fermi-lab/?level=core and one line for Jon: please check the follow-up's Continue button shows an arrow.

DO NOT TOUCH: every other line of games/fermi-lab/index.html; the four JavaScript-string arrows at :717, :820, :824, :917; docs/todo.md (it is 145 bytes under its cap); .github/workflows/; schools/assets/; any other game; any file the home lane's NEW-LOOK-REST is editing (games/* other than fermi-lab, scripts/check-theme.py, docs/handover/home.md).

SUCCESS CONDITION: The PR merges on green via python -X utf8 scripts/merge-pr.py <n> --watch (exit 0), after main is green again; verify-fermi-lab.py --selftest passes with the new check and plant; main's full run on the merge commit is green. On the live page the follow-up's button reads "Continue →". Claim released, both contracts handled (FERMI-CORE moved, this one saved), cloud.md done, nothing left open. Report: PR number, merge commit, run IDs.

STOP IF: the new check finds any other raw escape on Fermi Lab's screens (report where; do not fix beyond line 332); main is still red after Jon's dispatched run finishes (leave the PR open and report); fermi-lab is claimed or in progress in the home lane; any check fails twice with the same reading after a fix.

Thank you very much.
