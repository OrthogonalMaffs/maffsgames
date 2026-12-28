#!/usr/bin/env python3
# ci-line: Local browser pin (local_browser.py: the installed Playwright is compared with requirements-ci.txt's pin and one line says "matches" or "differs"; a missing package or browser says so and points to the Gate; planted versions, a missing pin and a missing browser) | --selftest
"""Say whether this machine's Playwright is the one CI uses (LOCAL-BROWSER-PIN, 15 Dec 2026).

    python -X utf8 scripts/local_browser.py            # prints one line
    python -X utf8 scripts/local_browser.py --selftest

CI runs Microsoft's Playwright image at the version pinned in requirements-ci.txt. A different Playwright brings a
different Chromium, and text can wrap differently (Surd Simplifier's 944 px fold failure on 11 Dec 2026 would not
reproduce locally). So a local fold, phone-fit or large-screen figure is trustworthy only when this line says
"matches". The measuring scripts (measure-phone-fit.py, measure-large-screen.py) print it once at their start.

The line is one of:
    local browser: matches (Playwright 1.63.0, the pin in requirements-ci.txt)
    local browser: differs (Playwright X, CI pins Y): local fold figures are a guide only, the PR's phone-fit is the judge
    local browser: Playwright 1.63.0 matches, but its Chromium is not installed (run `playwright install chromium`;
        if the download is refused, rely on the PR's phone-fit, which is the judge)
    local browser: Playwright is not installed here, or the pin cannot be read: rely on the PR's phone-fit, which is the judge
It never fails a run: it only reports.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REQ = os.path.join(HERE, "..", "requirements-ci.txt")
JUDGE = "the PR's phone-fit is the judge"


def pinned(req=REQ):
    """The version in the requirements file's `playwright==X` line, or None."""
    try:
        for line in open(req, encoding="utf-8"):
            m = re.match(r"\s*playwright\s*==\s*([0-9][0-9A-Za-z.\-+]*)", line)
            if m:
                return m.group(1)
    except OSError:
        pass
    return None


def installed():
    try:
        from importlib.metadata import version
        return version("playwright")
    except Exception:
        return None


def browser_present():
    """True if the installed Playwright's own Chromium is on disk, False if not, None if it cannot tell."""
    try:
        from playwright.sync_api import sync_playwright
        import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
        with sync_playwright() as p:
            return os.path.exists(p.chromium.executable_path)
    except Exception:
        return None


def describe(pin, have, browser):
    if not pin or not have:
        return "local browser: Playwright is not installed here, or the pin cannot be read: rely on the PR's phone-fit, which is the judge"
    if have != pin:
        return "local browser: differs (Playwright %s, CI pins %s): local fold figures are a guide only, %s" % (have, pin, JUDGE)
    if browser is False:
        return ("local browser: Playwright %s matches, but its Chromium is not installed (run `playwright install chromium`; "
                "if the download is refused, rely on the PR's phone-fit, which is the judge)" % have)
    return "local browser: matches (Playwright %s, the pin in requirements-ci.txt)" % have


def line():
    pin, have = pinned(), installed()
    return describe(pin, have, browser_present() if pin and have == pin else None)


def selftest():
    import tempfile
    fails = []

    def check(name, ok):
        print("  %s  %s" % ("PASS" if ok else "FAIL", name))
        if not ok:
            fails.append(name)
    check("same version: matches", describe("1.63.0", "1.63.0", True).startswith("local browser: matches"))
    check("same version, browser unknown: matches", describe("1.63.0", "1.63.0", None).startswith("local browser: matches"))
    d = describe("1.63.0", "1.58.2", None)
    check("different version: differs, guide only, names both versions and the Gate",
          d.startswith("local browser: differs") and "1.58.2" in d and "1.63.0" in d and "guide only" in d and JUDGE in d)
    b = describe("1.63.0", "1.63.0", False)
    check("browser missing: says so and points to the Gate", "not installed" in b and "playwright install" in b and "phone-fit" in b and "matches (" not in b)
    check("no Playwright: rely on the Gate", "phone-fit" in describe("1.63.0", None, None) and "matches (" not in describe("1.63.0", None, None))
    check("no pin: rely on the Gate", "phone-fit" in describe(None, "1.63.0", None))
    with tempfile.TemporaryDirectory() as td:
        f = os.path.join(td, "r.txt")
        open(f, "w", newline="").write("# playwright must equal the tag\nplaywright==1.99.1\nother==2\n")
        check("pin read from a requirements file, comments ignored", pinned(f) == "1.99.1")
        open(f, "w", newline="").write("# playwright==9.9.9 in a comment\nother==2\n")
        check("no playwright line: no pin", pinned(f) is None)
        check("missing file: no pin", pinned(os.path.join(td, "nope.txt")) is None)
    check("the real requirements-ci.txt has a pin", pinned() is not None)
    print("selftest: %s" % ("FAILED: " + ", ".join(fails) if fails else "PASS"))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(selftest() if "--selftest" in sys.argv[1:] else print(line()) or 0)
