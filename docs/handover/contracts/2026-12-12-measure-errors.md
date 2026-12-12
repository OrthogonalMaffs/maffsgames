# MEASURE-ERRORS (Project Claude, 12 Dec 2026; cloud lane; saved verbatim)

Recommended model and effort: Opus, high (shared measuring code that three Gate checks run through; a fault here makes checks pass while measuring less).
Lane: cloud, a fresh session. Send: now (the new look is merged and no lane is running). Branch: measure-errors from main (e9e49bf or later). PR to main; merge it yourself on green with scripts/merge-pr.py. Never force-push.

Hello, and thank you. This is the first task after the new look went live (PR #1034, squash-merged as e9e49bf on 12 Dec 2026). It also carries that PR's close-out.

TASK: Stop the shared driver measure_one() in scripts/measure-phone-fit.py from turning a programming error into a quiet note. Give it one explicit options object instead of each caller's hand-built argparse namespace, and carry the #1034 close-out.

ROOT CAUSE (shown):
- measure_one(browser, base, slug, size, args) (scripts/measure-phone-fit.py:472) reads attributes off whatever namespace its caller hands it: args.aa (:482), args.fonts (:494), args.katex_dir (:498), args.proxy_from_env (:476) and args.laptop (:529).
- It has three callers, and each builds that namespace differently:
  - its own main (:1052) passes the real CLI args;
  - check-contrast.py builds argparse.Namespace(aa, proxy_from_env, fonts, katex_dir) (:117);
  - survey-tap-targets.py builds argparse.Namespace(aa, fonts, katex_dir, proxy_from_env) in _phone_args (:375).
- Neither of the hand-built ones has .laptop. When START-LAPTOP added args.laptop on 12 Dec, check-contrast's driver raised AttributeError after the start screen.
- The whole driver is wrapped in "except Exception as exc: out['note'] = 'driver: ...'" (:657), so nothing failed outright: contrast silently measured 2 screens instead of 6 on 35953f6.
- 92e3e6f patched the one read with getattr(args, "laptop", False) (:529). That fixes the symptom at one call site only; the next new attribute will do the same.
- The same broad catch appears at :505, :518, :559 and :571, in check-contrast.py at :92, and in survey-tap-targets.py at :401, :409, :414 and :482.

CLASS CHECK: Yes, a bug class, on two counts.
(a) measure_one is shared infrastructure called from three scripts, each with its own untyped namespace: the missing-attribute bug can recur from any of them.
(b) The broad catch is the same shape in three scripts: a check that should fail on a code fault reports a note and measures less.
So the fix goes in the shared layer: one typed options object and one shared tuple of the errors a driver may tolerate. The getattr call-site patch is removed.

EXACT CHANGE:
0. Close-out of #1034 (first commit, per AGENTS.md:63): move each contract in docs/handover/contracts/ that #1034 merged (the new-look, NNL-SHARD, START-PICTURES and START-LAPTOP contracts) to docs/history/contracts/. Record #1034's merge commit e9e49bf, its route (new-look -> main, squash, merged on Jon's word) and main's run IDs on e9e49bf, as the rule says. Read docs/history/contracts/ for the existing form.
1. scripts/measure-phone-fit.py:
   - Add a frozen dataclass MeasureOptions with exactly the fields measure_one reads (today aa, laptop, fonts, katex_dir, proxy_from_env; check the body for any others), with no defaults for aa and laptop.
   - measure_one takes opts: MeasureOptions in place of args and reads only opts.
   - Remove the getattr at :529.
   - Its own main builds MeasureOptions from its CLI args in one place.
2. The same file: define DRIVER_ERRORS = (playwright.async_api.Error, asyncio.TimeoutError). Playwright's TimeoutError is a subclass of its Error. Import it so the module still loads without Playwright for --selftest.
   - Every except Exception in measure_one (:505, :518, :559, :571, :657) catches DRIVER_ERRORS only. Any other exception propagates and fails the run.
   - The route handler at :505: also keep it from swallowing a programming error.
3. scripts/check-contrast.py (:117, :92) and scripts/survey-tap-targets.py (:375, :401, :409, :414, :482):
   - Build pf.MeasureOptions / mpf.MeasureOptions instead of argparse.Namespace.
   - Narrow their catches to the shared DRIVER_ERRORS (imported from measure-phone-fit, never redefined).
4. Planted cases, offline, in each script's existing --selftest:
   - measure-phone-fit.py: a fake page whose evaluate raises AttributeError makes measure_one raise; one raising a Playwright Error is tolerated as today. MeasureOptions refuses construction without aa and laptop.
   - check-contrast.py: its selftest needs Chromium (:8). Add the planted programming-error case there, or a pure equivalent if one fits.
   - survey-tap-targets.py: the same planted case in its pure selftest.
5. docs/handover/cloud.md: record this task, the root cause above, and the close-out.

DO NOT TOUCH:
- Any game page, any measurement logic or threshold, the gate rules (gate_sizes, start_sizes, tall_sizes), phone-fit-state.json and contrast-state files.
- The DRIVER_ERRORS tuple: never widen it to make a run pass.
- Any other script that imports measure-phone-fit, unless it calls measure_one (then the same change, reported).
- LOCAL-BROWSER-PIN and the other post-freeze todo rows.

SUCCESS CONDITION:
- measure_one takes MeasureOptions and no caller passes an argparse namespace (grep shows none).
- No except Exception remains in measure_one, check-contrast.py's run wrapper or survey-tap-targets.py's driver paths.
- All three selftests pass, with the planted cases.
- The Gate and phone-fit-full (all modes) are green on the PR, and their results are identical to main's last runs. Contrast measures the same number of screens per game as on 92e3e6f; report that count.
- The PR is merged with merge-pr.py, and main's runs are green.
- Report to Jon in plain English: what changed, the run IDs, and the close-out done.

STOP IF (report and wait, don't patch):
- Narrowing a catch makes any game's run fail. That means a real driver error was being hidden. Report the game, the exception and where it is raised; do not add it to DRIVER_ERRORS.
- Any measurement, gate entry or contrast result changes against main.
- A caller needs a measure_one field that has no clear meaning for it (for example laptop in check-contrast). Report rather than guess a default.
- Any check fails twice with the same reading after a fix.

Thank you very much.
