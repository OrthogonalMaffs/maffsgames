# BROAD-CATCH-FIX (Project Claude, 12 Dec 2026; cloud lane; saved verbatim)

Recommended model and effort: Sonnet, medium (two small, well-defined changes using helpers MEASURE-ERRORS already built).
Lane: cloud (the MEASURE-ERRORS session, or a fresh one). Send: now. The home lane is running NEW-LOOK-REST (game pages, check-theme.py's lists, docs/handover/home.md); nothing below touches those. Branch: whatever this session may push to, from main (398e2a2 or later). PR to main; merge it yourself on green with scripts/merge-pr.py. Never force-push.

Thank you for MEASURE-ERRORS (#1036): clean work, and the close-out was spot on. This finishes it, as you offered.

TASK: Close the two places in scripts/measure-phone-fit.py where a programming error can still be swallowed: settle()'s catch and check_footer_pages()'s route handler.

ROOT CAUSE (shown on 398e2a2):
- settle() (scripts/measure-phone-fit.py:410) wraps its page.evaluate in "except Exception: sig, pending = None, 0" (:417). settle() runs after every press on every screen, and survey-tap-targets.py calls it too (mpf.settle). A programming error inside it reads as "no layout signature" and the wait carries on, so a check can measure the wrong moment without failing.
- check_footer_pages() (:144) registers its own route handler (:151-162) with page.route (:164), not through guarded_route. Playwright does not raise an exception thrown inside a route callback to the caller, so a programming error there is lost. MEASURE-ERRORS fixed exactly this for measure_one's handler: guarded_route(serve, route_faults) at :548, re-raised at :704-705.

CLASS CHECK: Yes, the same class MEASURE-ERRORS fixed: missing safety in shared functions called from several paths (settle from every measuring path and from survey-tap-targets; the footer check gates every normal-mode run in main :1042). Fix them with the shared pieces that already exist, DRIVER_ERRORS and guarded_route. No new mechanism.

EXACT CHANGE:
1. settle(): catch DRIVER_ERRORS only (Playwright Error and asyncio.TimeoutError, as defined in this file). Everything else propagates.
2. check_footer_pages(): wrap its route callback with guarded_route and a fault list, as measure_one does. After each width's pages are checked, and before the context closes, raise the first recorded fault.
3. --selftest, offline, planted cases:
   - settle() with a fake page whose evaluate raises AttributeError: it raises.
   - The same fake raising a Playwright Error: it is tolerated.
   - The footer route handler with a fake callback that raises AttributeError: check_footer_pages, or the guarded wrapper as it uses it, raises after the run.
   Each case must fail if the old code is put back.
4. docs/todo.md: add a row BROAD-CATCH-AUDIT. About 120 scripts in scripts/ contain "except Exception" (grep -c on 398e2a2). Some may hide programming errors the same way. Audit them, highest-traffic Gate checks first, keeping any catch that guards a genuine external failure. Owner: Project Claude to scope. Don't fix any of them here.
5. docs/handover/cloud.md: a short entry recording this task.

DO NOT TOUCH:
- MeasureOptions, DRIVER_ERRORS' members, guarded_route's behaviour, and measure_one's logic.
- Any measurement, threshold, gate rule (gate_sizes, start_sizes, tall_sizes) and every state file.
- Any other script's except clauses (they go to BROAD-CATCH-AUDIT).
- Game pages, check-theme.py, docs/handover/home.md (the home lane is in them).
- canon and AGENTS.md.

SUCCESS CONDITION:
- No "except Exception" remains in scripts/measure-phone-fit.py (grep shows none).
- The footer check's route handler is guarded.
- measure-phone-fit.py, check-contrast.py and survey-tap-targets.py selftests pass, including the new planted cases.
- The Gate and phone-fit-full (all modes) are green on the PR, with results identical to main's runs on 776f6b4. Contrast still measures 606 screens per mode.
- The PR is merged with merge-pr.py, and main's runs are green.
- The todo row and the cloud.md entry are in.
- Report to Jon in plain English with the run IDs.

STOP IF (report and wait, don't patch):
- Narrowing settle()'s catch makes any game's run fail. That means a real error was hidden there. Report the game and exception; don't widen the catch.
- The guarded footer handler raises on main's pages. Report the fault.
- Any measurement, gate entry or contrast count changes against main.
- Any check fails twice with the same reading after a fix.

Thank you very much.
