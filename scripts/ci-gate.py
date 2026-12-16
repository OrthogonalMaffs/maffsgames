#!/usr/bin/env python3
"""The Gate's rule (CI-SPEED, 15 Dec 2026; canon §7.8): a run passes when every job it needs passed, and no job was skipped,
except the content job when the plan selected no line to run.

    RESULTS=<JSON list of needs.*.result> CONTENT_RESULT=<needs.content.result> SELECTED_COUNT=<needs.plan.outputs.selected_count> \\
        python scripts/ci-gate.py
    python scripts/ci-gate.py --selftest

Until CI-SPEED the content job always started, so "skipped" never counted as a pass. Now the job's `if` keeps it from starting
when the plan's selected_count is 0 (a change that selects no verifier: a docs-only pull request or push). That skip is the
plan's own answer, so it is read from the plan's output: a skipped content job with a selected_count that is not exactly "0"
(it is more, or empty because the plan failed) fails the Gate like any other skipped job. One skip is excused, and only the
content job's; any other job that is not "success" fails.
"""
import json, os, sys


def judge(results, content, selected_count):
    """(ok, message). `results` is the list of every needed job's result, `content` the content job's, `selected_count` the
    plan's output as a string ("" when the plan wrote none)."""
    if not results:
        return False, "the Gate saw no job results"
    bad = [r for r in results if r != "success"]
    if content == "skipped":
        if (selected_count or "").strip() != "0":
            return False, ("the content job was skipped but the plan's selected_count is %r, not 0: a skip the plan did not "
                           "ask for fails the Gate" % (selected_count,))
        if "skipped" in bad:
            bad.remove("skipped")      # the content job's own, excused once, because the plan selected no line
    if bad:
        return False, "%d of %d job(s) did not pass" % (len(bad), len(results))
    return True, "%d job(s) passed%s" % (len(results), " (the content job skipped: the plan selected no line)"
                                         if content == "skipped" else "")


def selftest(judge_fn=judge):
    fails = []

    def check(name, got, want):
        ok = got[0] == want
        print("  %s  %s" % ("PASS" if ok else "FAIL", name))
        if not ok:
            fails.append(name)

    ok5 = ["success"] * 5
    skip5 = ["success", "success", "success", "skipped", "success"]
    check("every job passed", judge_fn(ok5, "success", "12"), True)
    check("content skipped and the plan selected no line: passes", judge_fn(skip5, "skipped", "0"), True)
    check("content skipped but the plan selected lines: fails (a bare skip is not a pass)", judge_fn(skip5, "skipped", "7"), False)
    check("content skipped and no selected_count (the plan failed): fails", judge_fn(skip5, "skipped", ""), False)
    check("content skipped and selected_count 00 or ' 0x': fails", judge_fn(skip5, "skipped", "0x"), False)
    check("content failed with selected_count 0: fails", judge_fn(["success", "success", "success", "failure", "success"],
                                                                   "failure", "0"), False)
    check("content cancelled: fails", judge_fn(["success", "success", "success", "cancelled", "success"], "cancelled", "0"), False)
    check("a second job skipped beside the content job: fails (one skip is excused)",
          judge_fn(["success", "skipped", "success", "skipped", "success"], "skipped", "0"), False)
    check("another job failed while content skipped on 0: fails",
          judge_fn(["success", "failure", "success", "skipped", "success"], "skipped", "0"), False)
    check("no results: fails", judge_fn([], "success", "3"), False)
    check("a job other than content skipped, content passed: fails",
          judge_fn(["success", "skipped", "success", "success", "success"], "success", "3"), False)
    return fails


def bare_skip(results, content, selected_count):
    """The planted fault: "skipped" counted as a pass, whatever the plan said."""
    if not results:
        return False, "no results"
    return all(r in ("success", "skipped") for r in results), "bare skip"


def main():
    if "--selftest" in sys.argv[1:]:
        fails = selftest()
        planted = selftest(bare_skip)
        caught = any("bare skip" in f for f in planted)
        print("  %s  planted fault (a bare \"skipped\" counted as a pass): %s" % ("PASS" if caught else "FAIL",
                                                                                "CAUGHT" if caught else "NOT CAUGHT"))
        print("selftest: %s" % ("FAILED: " + ", ".join(fails) if fails or not caught else "PASS"))
        return 1 if fails or not caught else 0
    raw = os.environ.get("RESULTS", "[]")
    try:
        results = json.loads(raw)
    except ValueError:
        print("::error::the Gate could not read RESULTS: %r" % raw[:80])
        return 1
    print(json.dumps(results))
    ok, msg = judge(results, os.environ.get("CONTENT_RESULT", ""), os.environ.get("SELECTED_COUNT", ""))
    print(msg)
    if not ok:
        print("::error::" + msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
