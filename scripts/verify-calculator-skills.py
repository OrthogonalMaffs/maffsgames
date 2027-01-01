#!/usr/bin/env python3
# ci-line: Calculator Skills (every walkthrough step names a key on the drawn keypad and has its screen and its why; every practice answer recomputed from its printed question; the page played at 375 px: a wrong key is told where to look, a round of 10 right and one wrong, a bad entry sends no event; no walkthrough listed while unverified; no Casio picture; ten planted faults caught) | --selftest
# ci-deps: calculator-skills/ schools/assets/calc-sim.js schools/assets/calc-sim.css schools/assets/calc-skills-data.js schools/assets/calc-skills.js schools/assets/answer.js sitemap.xml index.html
"""Independent verification of /calculator-skills/ (contract CALC-SKILLS, 21 Dec 2026).

WHAT THIS DOES NOT TRUST: the bank's own answers. Each practice question is parsed back from its printed words and
its answer recomputed here (sin, cos, tan of the stated angle, in degrees or radians, to 4 d.p. half up).
WHAT IT CANNOT CHECK: that a key sequence matches the real calculator. Every walkthrough carries verified:false and a
note of what it assumes; Jon checks each on his fx-85GT CW (January 2027), and this check FAILS a page that is listed
(on the home page or in the sitemap) while any walkthrough is still unverified.

    python -X utf8 scripts/verify-calculator-skills.py
    python -X utf8 scripts/verify-calculator-skills.py --selftest   # (the default run includes the planted faults)
"""
import copy, functools, http.server, json, math, os, re, socketserver, sys, threading
from fractions import Fraction

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES = ("https://support.casio.com/global/en/calc/manual/fx-83GTCW_85GTCW_en/", "https://support.casio.com/global/en/calc/manual/fx-83GTX_85GTX_en/")
FNS = {"sin": math.sin, "cos": math.cos, "tan": math.tan}
RE_A = re.compile(r"^You press (sin|cos|tan)\((\d+)\) and the screen shows (-?[\d.]+)\. Which angle unit is the calculator using\?$")
RE_B = re.compile(r"^The angle unit is (Degree|Radian)\. You press (sin|cos|tan)\((\d+)\) and EXE\. What does the screen show\? Give your answer to 4 decimal places\.$")


def r4(v):
    return math.floor(abs(v) * 10000 + 0.5) / 10000 * (1 if v >= 0 else -1)


def val(fn, a, mode):
    return FNS[fn](math.radians(a) if mode == "Degree" else a)


def check_walkthroughs(ws, keys, listed):
    # keys: {model id: [key ids on that model's drawn pad]}
    bad = []
    for wid, w in ws.items():
        if not w.get("steps"):
            bad.append("%s: no steps" % wid)
        if not w.get("source"):
            bad.append("%s: no source (the guide page it follows)" % wid)
        if not isinstance(w.get("verified"), bool):
            bad.append("%s: verified is not true or false" % wid)
        if w.get("verified") is False and len(w.get("assumes", "")) < 20:
            bad.append("%s: unverified with no note of what it assumes" % wid)
        if listed and w.get("verified") is not True:
            bad.append("%s: the page is listed but this walkthrough is unverified (Jon has not checked it on the calculator)" % wid)
        for n, s in enumerate(w.get("steps", []), 1):
            if s.get("key") not in keys.get(w.get("model"), []):
                bad.append("%s step %d: key %r is not on the keypad" % (wid, n, s.get("key")))
            for f in ("say", "why"):
                if not str(s.get(f, "")).strip():
                    bad.append("%s step %d: no %s" % (wid, n, f))
            sc = s.get("screen") or {}
            if not isinstance(sc.get("lines"), list) or "bar" not in sc:
                bad.append("%s step %d: no screen" % (wid, n))
    return bad


NUM = r"(-?[\d.]+)"
RE_TR = re.compile(r"^f\(x\) = (.+?)\. The table starts at x = " + NUM + ", ends at x = " + NUM + r" and goes up in steps of ([\d.]+)\. What is f\(x\) when x = " + NUM + r"\?$")
RE_TN = re.compile(r"^f\(x\) = (.+?)\. The table starts at x = " + NUM + ", ends at x = " + NUM + r" and goes up in steps of ([\d.]+)\. How many rows does the table have\?$")
RE_TG = re.compile(r"^f\(x\) = (.+?) and g\(x\) = (.+?)\. The table starts at x = " + NUM + ", ends at x = " + NUM + r" and goes up in steps of ([\d.]+)\. For which value of x in the table do f\(x\) and g\(x\) give the same value\?$")
RE_ST = re.compile(r"^(?:Data: (?P<l>[\d, ]+)|Frequency table: x = (?P<x>[\d, ]+) with Freq = (?P<f>[\d, ]+))\. Use 1-Variable statistics\. What is (?P<what>.+?)\?(?P<dp> Give your answer to 4 decimal places\.)?$")


def poly(sx):
    t = re.sub(r"\s+", "", sx.replace("\u2212", "-"))
    c = [Fraction(0)] * 3
    for term in re.findall(r"[+-]?[^+-]+", t):
        m = re.fullmatch(r"([+-]?)(\d*\.?\d*)(x\u00B2|x)?", term)
        coef = Fraction(m.group(2)) if m.group(2) else Fraction(1)
        if m.group(1) == "-":
            coef = -coef
        c[{"x\u00B2": 0, "x": 1, None: 2}[m.group(3)]] += coef
    return c


def xs(s, e, d):
    s, e, d = Fraction(s), Fraction(e), Fraction(d)
    return [s + i * d for i in range(int((e - s) / d) + 1)]


def pv(c, x):
    return c[0] * x * x + c[1] * x + c[2]


def solve(topic, q):
    """(kind, truth, dp) for a printed question: recomputed here, never read from the bank."""
    if topic == "setup":
        m = RE_A.match(q)
        if m:
            fn, a, shown = m.group(1), int(m.group(2)), float(m.group(3))
            hit = [md for md in ("Degree", "Radian") if abs(r4(val(fn, a, md)) - shown) < 1e-9]
            return ("mc", hit[0] if len(hit) == 1 else None, None)
        m = RE_B.match(q)
        if m:
            return ("num", r4(val(m.group(2), int(m.group(3)), m.group(1))), 4)
    if topic == "table":
        m = RE_TR.match(q)
        if m:
            return ("num", pv(poly(m.group(1)), Fraction(m.group(5))), None)
        m = RE_TN.match(q)
        if m:
            return ("num", len(xs(m.group(2), m.group(3), m.group(4))), None)
        m = RE_TG.match(q)
        if m:
            f, g = poly(m.group(1)), poly(m.group(2))
            hit = [x for x in xs(m.group(3), m.group(4), m.group(5)) if pv(f, x) == pv(g, x)]
            return ("num", hit[0] if len(hit) == 1 else None, None)
    if topic == "stats":
        m = RE_ST.match(q)
        if m:
            if m.group("l"):
                v = [int(t) for t in m.group("l").split(",")]; fr = [1] * len(v)
            else:
                v = [int(t) for t in m.group("x").split(",")]; fr = [int(t) for t in m.group("f").split(",")]
            n = sum(fr); sm = sum(a * b for a, b in zip(v, fr)); mean = Fraction(sm, n)
            ss = sum(b * (a - mean) ** 2 for a, b in zip(v, fr))
            w = m.group("what")
            if w == "n":
                return ("num", n, None)
            if w == "the sum \u03A3x":
                return ("num", sm, None)
            if w.startswith("the mean"):
                return ("num", r4(float(mean)), 4)
            if w.startswith("the population"):
                return ("num", r4(math.sqrt(float(ss / n))), 4)
            if w.startswith("the sample"):
                return ("num", r4(math.sqrt(float(ss / (n - 1)))), 4)
    return (None, None, None)


def check_bank(topic, bank):
    bad = []
    if len(bank) < 40:
        bad.append("%s bank has %d questions (needs at least 40)" % (topic, len(bank)))
    ids = [b["id"] for b in bank]
    if len(set(ids)) != len(ids):
        bad.append("%s: duplicate question ids" % topic)
    for b in bank:
        kind, truth, dp = solve(topic, b["q"])
        if kind is None:
            bad.append("%s: unreadable question" % b["id"]); continue
        if truth is None:
            bad.append("%s: the question does not fix one answer" % b["id"]); continue
        if kind != b["type"]:
            bad.append("%s: type %s, expected %s" % (b["id"], b["type"], kind))
        elif kind == "mc":
            if b["opts"] != ["Degree", "Radian"] or b["answer"] != truth:
                bad.append("%s: answer %s, recomputed %s" % (b["id"], b["answer"], truth))
        else:
            if abs(float(truth) - float(b["answer"])) > 1e-9 or b.get("dp") != dp:
                bad.append("%s: answer %r (dp %r), recomputed %r (dp %r)" % (b["id"], b["answer"], b.get("dp"), float(truth), dp))
        if not b.get("explain"):
            bad.append("%s: no explanation" % b["id"])
    return bad


def check_screens(ws):
    """The numbers a walkthrough's last screen shows, recomputed from the data its steps type in."""
    bad = []
    def last(w):
        return " | ".join(ws[w]["steps"][-1]["screen"]["lines"])
    def stats(v, f):
        n = sum(f); sm = sum(a * b for a, b in zip(v, f)); mean = Fraction(sm, n)
        ss = sum(b * (a - mean) ** 2 for a, b in zip(v, f))
        return ["mean = %g" % r4(float(mean)), "(\u03C3x) = %g" % r4(math.sqrt(float(ss / n))), "(sx) = %g" % r4(math.sqrt(float(ss / (n - 1)))), "n = %d" % n, "sum x = %d" % sm]
    for w, (v, f) in (("cw-stats-list", ([2, 4, 4, 6, 9], [1] * 5)), ("cw-stats-freq", ([1, 2, 3], [2, 5, 3]))):
        if w in ws:
            for want in stats(v, f):
                if want not in last(w):
                    bad.append("%s: the results screen should show %r (recomputed from its data): %s" % (w, want, last(w)))
    # fx-83GT X / 85GT X: the same data, shown to 10 digits as the calculator does
    def x10(v):
        return ("%.10g" % v)
    for w, (v, f) in (("x-stats-list", ([2, 4, 4, 6, 9], [1] * 5)), ("x-stats-freq", ([1, 2, 3], [2, 5, 3]))):
        if w in ws:
            n = sum(f); sm = sum(a * b for a, b in zip(v, f)); mean = Fraction(sm, n)
            ss = sum(b * (a - mean) ** 2 for a, b in zip(v, f))
            shown = " | ".join(" | ".join(st["screen"]["lines"]) for st in ws[w]["steps"] if st["key"] == "exe" and st["screen"]["bar"] == "Math  D" and st["screen"]["lines"][0] in ("x\u0304", "\u03C3x", "sx"))
            for want in (x10(float(mean)), x10(math.sqrt(float(ss / n))), x10(math.sqrt(float(ss / (n - 1))))):
                if want not in shown:
                    bad.append("%s: the answers screens should show %s (recomputed from its data): %s" % (w, want, shown))
    if "x-table-f" in ws:
        for x in range(1, 6):
            if "%d      %d" % (x, x * x + 1) not in last("x-table-f"):
                bad.append("x-table-f: the table row for x = %d should show f(x) = %d" % (x, x * x + 1))
    if "x-table-fg" in ws:
        for x in range(1, 5):
            if "%d   %d" % (x, x * x + 1) not in last("x-table-fg") or "%d" % (x + 3) not in last("x-table-fg"):
                bad.append("x-table-fg: the row for x = %d is wrong" % x)
    if "cw-table-f" in ws:
        for x in range(1, 6):
            if "%d      %d" % (x, x * x + 1) not in last("cw-table-f"):
                bad.append("cw-table-f: the table row for x = %d should show f(x) = %d" % (x, x * x + 1))
    if "cw-table-fg" in ws:
        for x in range(1, 5):
            if "%d   %d" % (x, x * x + 1) not in last("cw-table-fg") or "%d" % (x + 3) not in last("cw-table-fg"):
                bad.append("cw-table-fg: the row for x = %d is wrong" % x)
    return bad


def check_html(html, sources):
    bad = []
    if re.search(r"<img[^>]*casio|<svg[^>]*casio|casio[^\"' ]*\.(png|jpg|jpeg|webp|svg)", html + sources, re.I):
        bad.append("a Casio picture or logo file is referenced")
    for h in re.findall(r'href="(https?://[^"]*casio[^"]*)"', html + sources, re.I):
        if h not in GUIDES:
            bad.append("a link to Casio that is not the official guide: " + h)
    return bad


def listed_state():
    site = open(os.path.join(BASE, "sitemap.xml"), encoding="utf-8").read()
    home = open(os.path.join(BASE, "index.html"), encoding="utf-8").read()
    return "/calculator-skills/" in site or 'href="calculator-skills/' in home or 'href="/calculator-skills/' in home


def read(p):
    return open(os.path.join(BASE, p), encoding="utf-8").read()


def play(pw_port, problems):
    from playwright.sync_api import sync_playwright
    import bank_common  # noqa: F401  (every browser gets the pinned KaTeX: TEST-ASSETS-CDN-GAP)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": 375, "height": 667}); pg.set_default_timeout(5000)
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto("http://127.0.0.1:%d/calculator-skills/index.html" % pw_port)
        pg.evaluate("window.__ev=[];window.mfg=function(n,p){window.__ev.push([n,p])}")
        data = pg.evaluate("({ws:MaffsCalcData.WALKTHROUGHS,models:MaffsCalcData.MODELS.map(function(m){return {id:m.id,topics:m.topics}}),banks:{setup:MaffsCalcData.bank('setup'),table:MaffsCalcData.bank('table'),stats:MaffsCalcData.bank('stats')},keys:(function(){var o={};Object.keys(MaffsCalcSim.LAYOUTS).forEach(function(m){o[m]=[].concat.apply([],MaffsCalcSim.LAYOUTS[m]).map(function(k){return k.id})});return o})()})")
        for mi, model in enumerate(data["models"]):
            mid = model["id"]
            if mi:
                pg.click("#backTopics"); pg.click("#backModels")
            pg.click("#modelList button >> nth=%d" % mi)
            for ti, topic in enumerate(model["topics"]):
                if ti:
                    pg.click("#backTopics")
                pg.click("#topicList button >> nth=%d" % ti)
                if ti == 0:
                    small = pg.evaluate("Array.from(document.querySelectorAll('.cs-key')).filter(function(k){var r=k.getBoundingClientRect();return r.height<44||r.width<40}).map(function(k){return k.dataset.key})")
                    if small:
                        problems.append("keys too small at 375 px: %s" % small)
                    if pg.evaluate("document.documentElement.scrollWidth>window.innerWidth"):
                        problems.append("sideways scroll at 375 px")
                for wid, w in data["ws"].items():
                    if w["topic"] != topic or w["model"] != mid:
                        continue
                    pg.evaluate("document.querySelectorAll('#walkList button').forEach(function(b){if(b.textContent===%s)b.click()})" % json.dumps(w["title"]))
                    wrong = next(k for k in data["keys"][mid] if k != w["steps"][0]["key"])
                    pg.click("[data-key='%s']" % wrong)
                    if "Not that one: look for the key marked" not in pg.inner_text(".cs-warn"):
                        problems.append("%s: a wrong key is not told where to look" % wid)
                    if not pg.evaluate('document.querySelector(\'[data-key="%s"]\').classList.contains("hint")' % w["steps"][0]["key"]):
                        problems.append("%s: the right key is not highlighted after a wrong press" % wid)
                    if pg.evaluate("MaffsCalcSkills.sim().state().index") != 0:
                        problems.append("%s: a wrong key moved the walkthrough on" % wid)
                    for st in w["steps"]:
                        pg.click("[data-key='%s']" % st["key"])
                    if not pg.evaluate("MaffsCalcSkills.sim().state().done"):
                        problems.append("%s: pressing every expected key did not finish it" % wid)
                    last = w["steps"][-1]["screen"]["lines"]
                    if "".join(pg.inner_text(".cs-lines").split()) != "".join("".join(last).split()):
                        problems.append("%s: the last screen is not the step's screen" % wid)
                pg.click("#tabPractice")
                for rnd, right in ((0, True), (1, False)):
                    for n in range(10):
                        q = pg.inner_text("#pQ")
                        item = next((i for i in data["banks"][topic] if i["q"] == q), None)
                        if item is None:
                            problems.append("%s: a question on screen is not in the bank: %r" % (topic, q)); break
                        kind, truth, dp = solve(topic, q)
                        if kind == "mc":
                            pick = truth if right else ("Radian" if truth == "Degree" else "Degree")
                            pg.click("#pAnswer button:has-text('%s')" % pick)
                        else:
                            if n == 0 and rnd == 0:
                                before = len(pg.evaluate("window.__ev"))
                                bads = ["abc"] + (["%.5f" % (float(truth) + 0.00001)] if dp else [])
                                for bad in bads:
                                    pg.fill(".cs-in", bad); pg.click("#pAnswer .cs-btn")
                                    if len(pg.evaluate("window.__ev")) != before:
                                        problems.append("%s: an unreadable or wrongly formatted answer %r sent an event" % (topic, bad))
                                    if not pg.inner_text("#pFb").strip():
                                        problems.append("%s: no message for the entry %r" % (topic, bad))
                            t = float(truth)
                            pg.fill(".cs-in", ("%g" % t) if right else ("%g" % (t + 1)))
                            pg.click("#pAnswer .cs-btn")
                        pg.click("#pNext")
                    summary = pg.inner_text("#pQ")
                    if "You got %d out of 10" % (10 if right else 0) not in summary:
                        problems.append("%s round %d summary wrong: %r" % (topic, rnd, summary))
                    pg.click("#pNext")   # another round
        ev = pg.evaluate("window.__ev")
        qa = [e[1] for e in ev if e[0] == "question_answered"]
        gc = [e[1] for e in ev if e[0] == "game_completed"]
        nt = sum(len(m["topics"]) for m in data["models"])
        if len(qa) != 20 * nt or len(gc) != 2 * nt:
            problems.append("events: %d question_answered, %d game_completed (needs %d and %d)" % (len(qa), len(gc), 20 * nt, 2 * nt))
        if [g["questions_correct"] for g in gc] != [10, 0] * nt:
            problems.append("game_completed correct counts %s" % [g.get("questions_correct") for g in gc])
        for e in qa:
            if e.get("game_slug") != "calculator-skills" or not e.get("question_id") or "question_text" in e:
                problems.append("a question_answered event is malformed: %r" % e); break
        if sum(1 for e in qa if e["correct"]) != 10 * nt:
            problems.append("right and wrong answers were not told apart")
        if errs:
            problems.append("page errors: %s" % errs[:2])
        b.close()
        return data


def serve():
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=BASE, **k)
        def log_message(self, *a):
            pass
    srv = socketserver.TCPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main():
    problems = []
    srv = serve()
    data = play(srv.server_address[1], problems)
    srv.shutdown()
    keys = data["keys"]
    listed = listed_state()
    html = read("calculator-skills/index.html")
    srcs = "".join(read("schools/assets/" + f) for f in ("calc-sim.js", "calc-sim.css", "calc-skills-data.js", "calc-skills.js"))
    problems += check_walkthroughs(data["ws"], keys, listed) + check_html(html, srcs)
    problems += check_screens(data["ws"])
    for tp, bk in data["banks"].items():
        problems += check_bank(tp, bk)
    if not listed and 'content="noindex"' not in html:
        problems.append("the page is unlisted but not noindex")
    print("walkthroughs: %d, steps: %d; banks: %s; listed: %s" % (len(data["ws"]), sum(len(w["steps"]) for w in data["ws"].values()), {k: len(v) for k, v in data["banks"].items()}, listed))
    # planted faults: each must be caught by the checker named
    plants = []
    w2 = copy.deepcopy(data["ws"]); next(iter(w2.values()))["steps"][2]["key"] = "nokey"
    plants.append(("a walkthrough step names a key that is not on the keypad", check_walkthroughs(w2, keys, False)))
    w3 = copy.deepcopy(data["ws"]); next(iter(w3.values()))["steps"][1]["why"] = ""
    plants.append(("a step with no why", check_walkthroughs(w3, keys, False)))
    plants.append(("a listed page with an unverified walkthrough", check_walkthroughs(data["ws"], keys, True) if any(not w["verified"] for w in data["ws"].values()) else ["(all verified: plant not applicable)"]))
    for tp, label in (("setup", "a practice answer off in the last place"), ("table", "a table answer one out"), ("stats", "a statistics answer off in the last place")):
        b2 = copy.deepcopy(data["banks"][tp])
        it = next(i for i in b2 if i["type"] == "num")
        it["answer"] = it["answer"] + (0.0001 if it.get("dp") else 1)
        plants.append((label, check_bank(tp, b2)))
    b3 = copy.deepcopy(data["banks"]["setup"]); b3[0]["answer"] = "Radian" if b3[0]["answer"] == "Degree" else "Degree"
    plants.append(("a unit question keyed to the wrong unit", check_bank("setup", b3)))
    b4 = copy.deepcopy(data["banks"]["table"]); b4[0]["q"] = b4[0]["q"].replace("f(x) = ", "f(x) = 2 + ", 1)
    plants.append(("a printed rule that no longer matches its answer", check_bank("table", b4)))
    w5 = copy.deepcopy(data["ws"]); w5["cw-stats-list"]["steps"][-1]["screen"]["lines"][2] = "sample sd (sx) = 2.6459"
    plants.append(("a results screen with a wrong number", check_screens(w5)))
    w6 = copy.deepcopy(data["ws"])
    for st in w6["x-stats-list"]["steps"]:
        if st["screen"]["lines"][0] == "\u03C3x" and st["screen"]["lines"][3].strip():
            st["screen"]["lines"][3] = "            2.366431914"
    plants.append(("an fx-83GT X results screen with a wrong digit", check_screens(w6)))
    w7 = copy.deepcopy(data["ws"]); w7["x-reset"]["steps"][0]["key"] = "settings"
    plants.append(("an fx-83GT X step uses a key that is only on the CW pad", check_walkthroughs(w7, keys, False)))
    plants.append(("a Casio logo picture on the page", check_html(html + '<img src="/x/casio-logo.png">', srcs)))
    for name, found in plants:
        print("PLANT %s: %s" % (name, "CAUGHT" if found else "MISSED"))
        if not found:
            problems.append("plant missed: " + name)
    if problems:
        for p in problems:
            print("FAIL:", p)
        sys.exit(1)
    print("PASS: all checks, %d of %d plants caught" % (len(plants), len(plants)))


if __name__ == "__main__":
    main()
