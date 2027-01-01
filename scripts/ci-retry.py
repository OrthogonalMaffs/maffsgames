#!/usr/bin/env python3
"""Run one CI check line, once more if it fails (PROCESS-JAN 3, 1 Jan 2027).

    python3 scripts/ci-retry.py --label "X (all)" --timing timing.txt -- "python scripts/verify-x.py"
    python3 scripts/ci-retry.py --selftest

A line that fails and then passes is a pass, with a ::warning and a "retried" line in the timings file (label, scripts,
run id). Failing twice fails. A planted fault inside a check fails both times.

Only a line that drives a browser is run again: a script naming one of BROWSER below. A check without one reads files and
does sums, so it is deterministic; a second pass there would itself be a fault, and it is never tried.

A content verifier (a line running a scripts/verify-* script) checks a question's maths, often on random deals, so a
second try could miss what the first found. It is run again only when the first try's output shows that the browser
itself failed (BROWSER_FAILED) and reports no failed check (no line saying FAIL, other than one that starts PASS or OK).
Project Claude, 1 Jan 2027, 18:10."""
import argparse
import glob
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = re.compile(r"scripts/[\w.-]+\.(?:py|js)")
BROWSER = re.compile(r"sync_playwright|async_playwright|start_stub_server|chromium")
VERIFIER = re.compile(r"scripts/verify-[\w.-]+\.py")
BROWSER_FAILED = re.compile(r"playwright[\w.]*(?:TimeoutError|TargetClosedError)|Target page, context or browser has been closed"
                            r"|Error: .*net::ERR_")
FAILED_CHECK = re.compile(r"^(?!\s*(?:PASS|OK)\b).*\bFAIL(?:ED|S)?\b", re.M)


def may_retry(cmd, root=ROOT):
    """True when a script named in `cmd` drives a browser itself. Unreadable or no script: False."""
    for name in SCRIPT.findall(cmd):
        try:
            with open(os.path.join(root, name), encoding="utf-8") as f:
                if BROWSER.search(f.read()):
                    return True
        except OSError:
            pass
    return False


def browser_only(output):
    """True when a verifier's failed try shows a browser failure and no failed check."""
    return bool(BROWSER_FAILED.search(output)) and not FAILED_CHECK.search(output)


def _run(argv):
    """(exit code, output): the command's output goes to the log as it arrives, and is kept."""
    sys.stdout.flush()
    p = subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, env=dict(os.environ, PYTHONUNBUFFERED="1"))
    got = []
    for chunk in iter(lambda: p.stdout.read1(65536), b""):
        got.append(chunk)
        sys.stdout.buffer.write(chunk)
        sys.stdout.flush()
    return p.wait(), b"".join(got).decode("utf-8", "replace")


def _size(path):
    try:
        return os.path.getsize(path)
    except (OSError, TypeError):
        return None


def run_line(cmd, label, timing=None, root=ROOT, shell=("bash", "-c"), say=print):
    """The line's exit code: the first run's, or the second's when a second run is allowed."""
    before = _size(timing)
    code, output = _run(list(shell) + [cmd])
    if code == 0 or not may_retry(cmd, root):
        return code
    if VERIFIER.search(cmd) and not browser_only(output):
        say("%s: not run again (a verifier is, only when the browser itself failed and no check did)" % label)
        return code
    say("::warning::second try: %s failed (exit %d); running it once more" % (label, code))
    if before is not None:
        with open(timing, "r+b") as f:
            f.truncate(before)   # the failed try's unit times are not a measure of anything
    code = _run(list(shell) + [cmd])[0]
    if code == 0:
        scripts = " ".join(sorted(set(SCRIPT.findall(cmd))))
        run = os.environ.get("GITHUB_RUN_ID", "local")
        note = "retried  %s  [%s; run %s] passed on its second try" % (label, scripts, run)
        say("::warning::" + note)
        if timing:
            with open(timing, "a", encoding="utf-8", newline="") as f:
                f.write(note + "\n")
    return code


def selftest():
    bad = []
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "scripts"))
        for name, text in (("scripts/browser.py", "# sync_playwright\n"), ("scripts/sums.py", "# arithmetic\n"),
                           ("scripts/verify-x.py", "# sync_playwright\n")):
            with open(os.path.join(d, name), "w", encoding="utf-8", newline="") as f:
                f.write(text)
        timing, flag = os.path.join(d, "t.txt"), os.path.join(d, "ran")

        def case(name, cmd, want, runs, noted):
            for p in (flag,):
                if os.path.exists(p):
                    os.remove(p)
            with open(timing, "w", encoding="utf-8", newline="") as f:
                f.write("head\n")
            said = []
            full = "echo x >> '%s'; echo 'unit  a :: b  (1.0s)' >> '%s'; %s" % (flag, timing, cmd)
            code = run_line(full, "L", timing, root=d, say=said.append)
            with open(timing, encoding="utf-8") as f:
                rows = f.read().splitlines()
            with open(flag, encoding="utf-8") as f:
                n = len(f.read().splitlines())
            ok = ((code == 0) is want and n == runs and any(r.startswith("retried  L") for r in rows) is noted
                  and sum(r.startswith("unit") for r in rows) == 1)
            print("  %s  %s" % ("PASS" if ok else "FAIL", name))
            if not ok:
                bad.append(name)

        flaky = "test $(wc -l < '%s') -ge 2" % flag
        case("a browser line that passes first time runs once", "true # scripts/browser.py", True, 1, False)
        case("a browser line that fails once then passes: passes, noted, one set of unit times",
             flaky + " # scripts/browser.py", True, 2, True)
        case("a browser line that fails twice (a planted fault) fails", "false # scripts/browser.py", False, 2, False)
        case("a line with no browser is never run again, even if a second run would pass", flaky + " # scripts/sums.py",
             False, 1, False)
        case("a line naming no script is never run again", flaky, False, 1, False)
        timed_out = "echo 'playwright._impl._errors.TimeoutError: Page.click: Timeout 30000ms exceeded.'; " + flaky
        case("a verifier that timed out in the browser, no check failed: run again, may pass",
             timed_out + " # scripts/verify-x.py", True, 2, True)
        case("a verifier whose first try says FAIL and whose second would pass: fails, run once",
             "echo '  FAIL  q12: the answer is wrong'; " + timed_out + " # scripts/verify-x.py", False, 1, False)
        case("a verifier that failed with no browser failure: run once", flaky + " # scripts/verify-x.py", False, 1, False)
        case("a verifier's PASS line naming a planted FAIL does not block the second try",
             "echo 'PASS  planted fault: FAIL as it should'; " + timed_out + " # scripts/verify-x.py", True, 2, True)
    print("selftest " + ("FAILED" if bad else "passed"))
    return 1 if bad else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--label", default="")
    ap.add_argument("--timing")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--list", action="store_true", help="name the verifiers that are never re-run")
    ap.add_argument("cmd", nargs="?")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if a.list:
        for path in sorted(glob.glob(os.path.join(ROOT, "scripts", "verify-*.py"))):
            name = "scripts/" + os.path.basename(path)
            if not may_retry(name):
                print(name)
        return 0
    if not a.cmd:
        ap.error("a command is needed")
    return run_line(a.cmd, a.label, a.timing)


if __name__ == "__main__":
    sys.exit(main())
